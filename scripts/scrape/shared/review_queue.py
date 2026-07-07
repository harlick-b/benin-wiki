from __future__ import annotations

from typing import Any

from .json_io import read_json, write_json_atomic
from .paths import REVIEW_QUEUE_PATH


EMPTY_REVIEW_QUEUE = {
    "registry_type": "review_queue",
    "description": "Queue of scraper snapshots requiring review.",
    "entry_schema": {},
    "items": [],
}


def load_review_queue() -> dict[str, Any]:
    return read_json(REVIEW_QUEUE_PATH, EMPTY_REVIEW_QUEUE)


def should_queue(metadata: dict[str, Any]) -> bool:
    if metadata["change_status"] in {"new_source", "changed", "metadata_only_change", "blocked", "failed"}:
        return True
    if metadata["change_status"] == "unchanged":
        return False
    return any(flag in metadata["policy_flags"] for flag in ("manual_review_required", "needs_manual_capture"))


def review_status_for(metadata: dict[str, Any]) -> str:
    if "blocked" in metadata["policy_flags"]:
        return "needs_manual_capture"
    if metadata["source_classification"] == "EARLY_SIGNAL":
        return "needs_verification"
    if "manual_review_required" in metadata["policy_flags"]:
        return "pending"
    return "pending"


def add_review_item(queue: dict[str, Any], metadata: dict[str, Any]) -> dict[str, Any] | None:
    if not should_queue(metadata):
        return None
    review_item_id = f"review-{metadata['snapshot_id']}"
    for item in queue.get("items", []):
        if item.get("review_item_id") == review_item_id:
            return item
    item = {
        "review_item_id": review_item_id,
        "source_id": metadata["source_id"],
        "snapshot_id": metadata["snapshot_id"],
        "collector_id": metadata["collector_id"],
        "raw_path": metadata["raw_path"],
        "source_url": metadata["source_url"],
        "title": metadata.get("title", ""),
        "detected_at": metadata["captured_at"],
        "change_status": metadata["change_status"],
        "storage_profile": metadata["storage_profile"],
        "review_status": review_status_for(metadata),
        "review_reason": ", ".join(metadata["policy_flags"]) or metadata["change_status"],
        "priority": metadata.get("priority", "medium"),
        "policy_flags": metadata["policy_flags"],
        "llm_allowed": metadata["llm_allowed"],
        "recommended_action": metadata.get("recommended_action", "verify"),
        "extraction_draft_path": "",
        "assigned_to": "",
        "review_notes": "",
    }
    queue.setdefault("items", []).append(item)
    return item


def save_review_queue(queue: dict[str, Any]) -> None:
    write_json_atomic(REVIEW_QUEUE_PATH, queue)
