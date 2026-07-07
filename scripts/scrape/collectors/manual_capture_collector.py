from __future__ import annotations

from pathlib import Path

from scripts.scrape.shared.json_io import read_json
from scripts.scrape.shared.models import CaptureCandidate, CollectorContext, ManualAttestation
from scripts.scrape.shared.paths import REGISTRY_ROOT, ROOT


MANUAL_INTAKE_PATH = REGISTRY_ROOT / "manual-intake.json"


def _path_from_raw_path(raw_path: str) -> Path:
    path = Path(raw_path)
    if not path.is_absolute():
        path = ROOT / path
    return path


def _storage_profile(item: dict[str, object]) -> str:
    explicit = str(item.get("storage_profile", "")).strip()
    if explicit:
        return explicit
    source_type = str(item.get("source_type", ""))
    platform = str(item.get("platform", ""))
    if source_type == "screenshot":
        return "screenshot_internal"
    if platform in {"facebook", "x", "linkedin"}:
        return "metadata_only"
    return "full_raw_allowed"


def _classification(item: dict[str, object]) -> str:
    explicit = str(item.get("source_classification", "")).strip()
    if explicit:
        return explicit
    if str(item.get("platform", "")) in {"facebook", "x", "linkedin"}:
        return "EARLY_SIGNAL"
    return "PUBLIC_SOURCE"


def _public_reuse(item: dict[str, object]) -> str:
    explicit = str(item.get("public_reuse", "")).strip()
    if explicit:
        return explicit
    if _classification(item) == "EARLY_SIGNAL":
        return "forbidden_until_publicly_verified"
    return "allowed_with_review"


def collect(context: CollectorContext) -> list[CaptureCandidate]:
    registry = read_json(MANUAL_INTAKE_PATH, {"items": []})
    candidates: list[CaptureCandidate] = []
    for item in registry.get("items", [])[: context.limit]:
        raw_path = str(item.get("raw_path", ""))
        source_url = str(item.get("source_url", raw_path))
        path = _path_from_raw_path(raw_path) if raw_path else None
        content = b""
        extension = "txt"
        flags = ["manual_review_required"]
        error_code = ""
        error_message = ""
        if path is not None and path.exists() and path.is_file():
            content = path.read_bytes()
            extension = path.suffix.lstrip(".") or "txt"
        elif _storage_profile(item) == "full_raw_allowed":
            flags.append("missing_manual_raw_file")
            error_code = "missing_manual_raw_file"
            error_message = f"manual raw path does not exist: {raw_path}"

        platform = str(item.get("platform", "manual") or "manual")
        source_type = "social_post" if platform in {"facebook", "x", "linkedin"} else "manual_capture"
        candidate = CaptureCandidate(
            collector_id="manual_capture_collector",
            source_url=source_url or raw_path,
            canonical_url=source_url or raw_path,
            platform=platform,
            source_type=source_type,
            capture_method="manual_capture",
            storage_profile=_storage_profile(item),
            source_classification=_classification(item),
            sensitivity=str(item.get("sensitivity", "") or "PUBLIC"),
            verification_status=str(item.get("verification_status", "") or "pending"),
            public_reuse=_public_reuse(item),
            content_bytes=content,
            normalized_text=content.decode("utf-8", errors="ignore"),
            file_extension=extension,
            title=str(item.get("id", "") or source_url or raw_path),
            linked_actor_ids=list(item.get("actor_ids", [])),
            policy_flags=flags,
            priority=str(item.get("priority", "") or "medium"),
            recommended_action=str(item.get("recommended_action", "") or "verify"),
            manual_attestation=ManualAttestation(
                capture_basis=str(item.get("capture_basis", "") or "user_supplied"),
                no_private_data=bool(item.get("no_private_data", False)),
                not_logged_in_required=bool(item.get("not_logged_in_required", False)),
                review_required_before_extraction=True,
            ),
            error_code=error_code,
            error_message=error_message,
        )
        candidates.append(candidate)
    return candidates
