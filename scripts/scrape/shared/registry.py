from __future__ import annotations

from typing import Any

from .json_io import read_json, write_json_atomic
from .paths import SOURCE_REGISTRY_PATH


EMPTY_SOURCE_REGISTRY = {
    "registry_type": "source_registry",
    "description": "Scraper-owned source registry.",
    "entry_schema": {},
    "items": [],
}


def load_source_registry() -> dict[str, Any]:
    return read_json(SOURCE_REGISTRY_PATH, EMPTY_SOURCE_REGISTRY)


def find_source(registry: dict[str, Any], source_id: str) -> dict[str, Any] | None:
    for item in registry.get("items", []):
        if item.get("source_id") == source_id:
            return item
    return None


def detect_change(existing: dict[str, Any] | None, content_hash: str, text_hash: str, metadata_hash: str) -> str:
    if existing is None:
        return "new_source"
    if existing.get("latest_content_sha256") == content_hash and existing.get("latest_normalized_text_sha256") == text_hash:
        if existing.get("latest_metadata_sha256", "") != metadata_hash:
            return "metadata_only_change"
        return "unchanged"
    return "changed"


def update_source_registry(registry: dict[str, Any], metadata: dict[str, Any]) -> dict[str, Any]:
    source_id = metadata["source_id"]
    now = metadata["captured_at"]
    existing = find_source(registry, source_id)
    snapshot_entry = {
        "snapshot_id": metadata["snapshot_id"],
        "captured_at": now,
        "change_status": metadata["change_status"],
        "raw_path": metadata["raw_path"],
        "content_sha256": metadata["content_sha256"],
        "normalized_text_sha256": metadata["normalized_text_sha256"],
    }
    if existing is None:
        existing = {
            "source_id": source_id,
            "collector_id": metadata["collector_id"],
            "source_url": metadata["source_url"],
            "canonical_url": metadata["canonical_url"],
            "platform": metadata["platform"],
            "source_type": metadata["source_type"],
            "publisher": metadata.get("publisher", ""),
            "linked_actor_ids": metadata.get("linked_actor_ids", []),
            "linked_account_id": metadata.get("linked_account_id", ""),
            "source_classification": metadata["source_classification"],
            "sensitivity": metadata["sensitivity"],
            "verification_status": metadata["verification_status"],
            "public_reuse": metadata["public_reuse"],
            "first_seen_at": now,
            "last_checked_at": now,
            "last_changed_at": now if metadata["change_status"] in {"new_source", "changed"} else "",
            "latest_snapshot_id": metadata["snapshot_id"],
            "latest_content_sha256": metadata["content_sha256"],
            "latest_normalized_text_sha256": metadata["normalized_text_sha256"],
            "latest_metadata_sha256": metadata["metadata_sha256"],
            "review_status": "pending",
            "snapshots": [snapshot_entry],
            "notes": "",
        }
        registry.setdefault("items", []).append(existing)
        return existing

    existing["last_checked_at"] = now
    existing["source_url"] = metadata["source_url"]
    existing["canonical_url"] = metadata["canonical_url"]
    existing["source_classification"] = metadata["source_classification"]
    existing["sensitivity"] = metadata["sensitivity"]
    existing["verification_status"] = metadata["verification_status"]
    existing["public_reuse"] = metadata["public_reuse"]
    if metadata["change_status"] != "unchanged":
        existing["last_changed_at"] = now
        existing["latest_snapshot_id"] = metadata["snapshot_id"]
        existing["latest_content_sha256"] = metadata["content_sha256"]
        existing["latest_normalized_text_sha256"] = metadata["normalized_text_sha256"]
        existing["latest_metadata_sha256"] = metadata["metadata_sha256"]
        existing.setdefault("snapshots", []).append(snapshot_entry)
    return existing


def save_source_registry(registry: dict[str, Any]) -> None:
    write_json_atomic(SOURCE_REGISTRY_PATH, registry)
