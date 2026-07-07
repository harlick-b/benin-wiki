from __future__ import annotations

import argparse
import importlib
import uuid
from typing import Any

from .hashing import sha256_text
from .logging_utils import append_run_log, now_iso
from .models import CaptureCandidate, CollectorContext
from .policy import PolicyError, enforce_candidate_policy, llm_allowed, sanitize_url
from .registry import detect_change, find_source, load_source_registry, save_source_registry, update_source_registry
from .review_queue import add_review_item, load_review_queue, save_review_queue
from .storage import content_hash, normalized_text_hash, write_snapshot_files
from .targets import load_enabled_targets


COLLECTOR_MODULES = {
    "manual_capture_collector": "scripts.scrape.collectors.manual_capture_collector",
    "official_web_collector": "scripts.scrape.collectors.official_web_collector",
    "conseil_des_ministres_collector": "scripts.scrape.collectors.conseil_des_ministres_collector",
    "procurement_collector": "scripts.scrape.collectors.procurement_collector",
    "facebook_collector": "scripts.scrape.collectors.facebook_collector",
    "x_collector": "scripts.scrape.collectors.x_collector",
    "linkedin_collector": "scripts.scrape.collectors.linkedin_collector",
}


def stable_source_id(collector_id: str, canonical_url: str) -> str:
    digest = sha256_text(f"{collector_id}:{canonical_url}")[:16]
    return f"src-{collector_id.replace('_collector', '').replace('_', '-')}-{digest}"


def snapshot_id_for(source_id: str, captured_at: str, content_digest: str) -> str:
    stamp = captured_at.replace("-", "").replace(":", "").replace(".", "").replace("Z", "")
    return f"{source_id}-{stamp}-{content_digest[:10]}-{uuid.uuid4().hex[:8]}"


def load_collector(collector_id: str):
    if collector_id not in COLLECTOR_MODULES:
        raise ValueError(f"unknown collector_id: {collector_id}")
    module = importlib.import_module(COLLECTOR_MODULES[collector_id])
    return module.collect


def process_candidate(candidate: CaptureCandidate, dry_run: bool) -> dict[str, Any]:
    captured_at = now_iso()
    source_url = sanitize_url(candidate.source_url)
    canonical_url = sanitize_url(candidate.canonical_url or candidate.source_url)
    source_id = stable_source_id(candidate.collector_id, canonical_url)
    content_digest = content_hash(candidate)
    text_digest = normalized_text_hash(candidate)
    policy_flags = enforce_candidate_policy(candidate)
    metadata_digest = sha256_text(f"{canonical_url}\n{candidate.title}\n{candidate.storage_profile}\n{policy_flags}")

    source_registry = load_source_registry()
    existing = find_source(source_registry, source_id)
    change_status = "blocked" if candidate.storage_profile == "blocked" else detect_change(
        existing,
        content_digest,
        text_digest,
        metadata_digest,
    )
    if candidate.error_code and change_status != "blocked":
        change_status = "failed"
    snapshot_id = snapshot_id_for(source_id, captured_at, content_digest)
    previous_snapshot_id = existing.get("latest_snapshot_id", "") if existing else ""
    metadata: dict[str, Any] = {
        "snapshot_id": snapshot_id,
        "collector_id": candidate.collector_id,
        "source_id": source_id,
        "source_url": source_url,
        "canonical_url": canonical_url,
        "platform": candidate.platform,
        "source_type": candidate.source_type,
        "captured_at": captured_at,
        "capture_method": candidate.capture_method,
        "storage_profile": candidate.storage_profile,
        "raw_path": "",
        "content_sha256": content_digest,
        "normalized_text_sha256": text_digest,
        "metadata_sha256": metadata_digest,
        "change_status": change_status,
        "source_classification": candidate.source_classification,
        "sensitivity": candidate.sensitivity,
        "verification_status": candidate.verification_status,
        "public_reuse": candidate.public_reuse,
        "policy_flags": policy_flags,
        "llm_allowed": llm_allowed(candidate),
        "http_status": candidate.http_status,
        "content_type": candidate.headers.get("Content-Type", ""),
        "previous_snapshot_id": previous_snapshot_id,
        "title": candidate.title,
        "publisher": candidate.publisher,
        "linked_actor_ids": candidate.linked_actor_ids,
        "linked_account_id": candidate.linked_account_id,
        "priority": candidate.priority,
        "recommended_action": candidate.recommended_action,
        "error_code": candidate.error_code,
        "error_message": candidate.error_message,
    }
    if candidate.manual_attestation is not None:
        metadata["manual_attestation"] = candidate.manual_attestation.to_dict()

    if dry_run:
        append_run_log(
            {
                "collector_id": candidate.collector_id,
                "source_url": source_url,
                "snapshot_id": snapshot_id,
                "dry_run": True,
                "change_status": change_status,
                "policy_flags": policy_flags,
            }
        )
        return metadata

    metadata = write_snapshot_files(candidate, snapshot_id, captured_at, metadata)
    update_source_registry(source_registry, metadata)
    save_source_registry(source_registry)

    review_queue = load_review_queue()
    review_item = add_review_item(review_queue, metadata)
    save_review_queue(review_queue)
    append_run_log(
        {
            "collector_id": candidate.collector_id,
            "source_url": source_url,
            "snapshot_id": snapshot_id,
            "dry_run": False,
            "change_status": change_status,
            "review_item_id": review_item.get("review_item_id", "") if review_item else "",
            "policy_flags": policy_flags,
        }
    )
    return metadata


def run_collector(collector_id: str, mode: str = "scheduled", limit: int = 25, dry_run: bool = False) -> list[dict[str, Any]]:
    targets = load_enabled_targets(collector_id)
    context = CollectorContext(mode=mode, limit=limit, dry_run=dry_run, targets=targets[:limit])
    collect = load_collector(collector_id)
    results: list[dict[str, Any]] = []
    for candidate in collect(context):
        try:
            results.append(process_candidate(candidate, dry_run=dry_run))
        except PolicyError as error:
            blocked = CaptureCandidate(
                collector_id=collector_id,
                source_url=candidate.source_url,
                canonical_url=candidate.canonical_url,
                platform=candidate.platform,
                source_type=candidate.source_type,
                capture_method=candidate.capture_method,
                storage_profile="blocked",
                source_classification=candidate.source_classification,
                sensitivity=candidate.sensitivity,
                verification_status="rejected",
                public_reuse="forbidden_confidential",
                title=candidate.title,
                policy_flags=[*candidate.policy_flags, "policy_error", "blocked"],
                error_code="policy_error",
                error_message=str(error),
            )
            results.append(process_candidate(blocked, dry_run=dry_run))
    return results


def parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run an approved Benin Gov Wiki collector.")
    parser.add_argument("collector_id", choices=sorted(COLLECTOR_MODULES))
    parser.add_argument("--mode", default="scheduled", choices=["scheduled", "manual", "backfill"])
    parser.add_argument("--limit", type=int, default=25)
    parser.add_argument("--dry-run", action="store_true")
    return parser


def main() -> int:
    args = parser().parse_args()
    results = run_collector(args.collector_id, mode=args.mode, limit=args.limit, dry_run=args.dry_run)
    print(f"processed {len(results)} candidate(s)")
    return 0
