from __future__ import annotations

import json
from pathlib import Path

from .hashing import sha256_bytes, sha256_text
from .json_io import write_json_atomic
from .models import CaptureCandidate
from .paths import RAW_SNAPSHOT_ROOT, ROOT, WIKI_ROOT
from .policy import redact_headers


def assert_not_wiki_path(path: Path) -> None:
    resolved = path.resolve()
    try:
        resolved.relative_to(WIKI_ROOT.resolve())
    except ValueError:
        return
    raise ValueError(f"scraper attempted to write under wiki/: {path}")


def relative_to_root(path: Path) -> str:
    return path.resolve().relative_to(ROOT.resolve()).as_posix()


def write_snapshot_files(
    candidate: CaptureCandidate,
    snapshot_id: str,
    captured_at: str,
    metadata: dict[str, object],
) -> dict[str, object]:
    day = captured_at[:10].split("-")
    snapshot_dir = RAW_SNAPSHOT_ROOT / candidate.collector_id / day[0] / day[1] / day[2] / snapshot_id
    assert_not_wiki_path(snapshot_dir)
    snapshot_dir.mkdir(parents=True, exist_ok=True)

    if candidate.storage_profile == "blocked":
        content_name = "blocked.json"
        content_bytes = json.dumps(
            {
                "source_url": candidate.source_url,
                "error_code": candidate.error_code,
                "error_message": candidate.error_message,
                "policy_flags": metadata["policy_flags"],
            },
            ensure_ascii=False,
            indent=2,
        ).encode("utf-8")
    elif candidate.storage_profile in {"metadata_only", "link_or_id_only"}:
        content_name = "signal-envelope.json"
        content_bytes = json.dumps(
            {
                "source_url": candidate.source_url,
                "canonical_url": candidate.canonical_url,
                "title": candidate.title,
                "platform": candidate.platform,
                "storage_profile": candidate.storage_profile,
            },
            ensure_ascii=False,
            indent=2,
        ).encode("utf-8")
    else:
        content_name = f"content.{candidate.file_extension.lstrip('.') or 'txt'}"
        content_bytes = candidate.content_bytes

    content_path = snapshot_dir / content_name
    assert_not_wiki_path(content_path)
    content_path.write_bytes(content_bytes)
    metadata["raw_path"] = relative_to_root(content_path)

    if candidate.headers:
        headers_path = snapshot_dir / "headers.json"
        write_json_atomic(headers_path, redact_headers(candidate.headers))
        metadata["headers_path"] = relative_to_root(headers_path)

    metadata_path = snapshot_dir / "metadata.json"
    write_json_atomic(metadata_path, metadata)
    metadata["metadata_path"] = relative_to_root(metadata_path)
    return metadata


def content_hash(candidate: CaptureCandidate) -> str:
    if candidate.storage_profile in {"metadata_only", "link_or_id_only", "blocked"}:
        payload = f"{candidate.canonical_url}\n{candidate.title}\n{candidate.storage_profile}".encode("utf-8")
        return sha256_bytes(payload)
    return sha256_bytes(candidate.content_bytes)


def normalized_text_hash(candidate: CaptureCandidate) -> str:
    if candidate.normalized_text:
        return sha256_text(candidate.normalized_text)
    try:
        return sha256_text(candidate.content_bytes.decode("utf-8", errors="ignore"))
    except Exception:
        return sha256_text("")
