from __future__ import annotations

from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

from .models import CaptureCandidate, OFFICIAL_COLLECTORS, SOCIAL_COLLECTORS


SAFE_HEADERS = {"cache-control", "content-type", "etag", "last-modified"}
SENSITIVE_QUERY_TOKENS = (
    "access_token",
    "auth",
    "code",
    "credential",
    "key",
    "password",
    "secret",
    "session",
    "sig",
    "signature",
    "token",
)
BLOCKED_STORAGE_PROFILES = {"blocked"}
LLM_BLOCKING_PROFILES = {"blocked", "screenshot_internal", "link_or_id_only", "metadata_only"}
LLM_BLOCKING_CLASSIFICATIONS = {"CONFIDENTIAL_CACTUCE", "RESTRICTED"}
LLM_BLOCKING_SENSITIVITIES = {"CONFIDENTIAL_CACTUCE", "RESTRICTED"}


class PolicyError(ValueError):
    pass


def sanitize_url(url: str) -> str:
    parts = urlsplit(url)
    safe_params = []
    for key, value in parse_qsl(parts.query, keep_blank_values=True):
        lowered = key.lower()
        if any(token in lowered for token in SENSITIVE_QUERY_TOKENS):
            safe_params.append((key, "REDACTED"))
        else:
            safe_params.append((key, value))
    return urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(safe_params), parts.fragment))


def redact_headers(headers: dict[str, str]) -> dict[str, str]:
    redacted = {}
    for key, value in headers.items():
        lowered = key.lower()
        if lowered in SAFE_HEADERS:
            redacted[key] = value
        elif lowered in {"authorization", "cookie", "set-cookie"} or "token" in lowered or "session" in lowered:
            redacted[key] = "REDACTED"
    return redacted


def llm_allowed(candidate: CaptureCandidate) -> bool:
    if candidate.storage_profile in LLM_BLOCKING_PROFILES:
        return False
    if candidate.source_classification in LLM_BLOCKING_CLASSIFICATIONS:
        return False
    if candidate.sensitivity in LLM_BLOCKING_SENSITIVITIES:
        return False
    if any(flag in candidate.policy_flags for flag in ("unclear_permission", "private_data_risk", "manual_review_required")):
        return False
    return candidate.platform not in {"facebook", "x", "linkedin"}


def enforce_candidate_policy(candidate: CaptureCandidate) -> list[str]:
    flags = list(dict.fromkeys(candidate.policy_flags))
    if candidate.collector_id in SOCIAL_COLLECTORS:
        flags.append("social_signal_only")
        if candidate.source_classification != "EARLY_SIGNAL":
            raise PolicyError("social collectors must classify captures as EARLY_SIGNAL")
        if candidate.public_reuse != "forbidden_until_publicly_verified":
            raise PolicyError("social captures must default to forbidden_until_publicly_verified")
    if candidate.collector_id in OFFICIAL_COLLECTORS and candidate.storage_profile != "full_raw_allowed":
        flags.append("official_source_not_full_raw")
    if candidate.storage_profile in BLOCKED_STORAGE_PROFILES:
        flags.append("blocked")
    if candidate.capture_method == "manual_capture":
        flags.append("manual_review_required")
        if candidate.manual_attestation is None:
            raise PolicyError("manual captures require an attestation")
        if not candidate.manual_attestation.no_private_data:
            flags.append("private_data_risk")
        if not candidate.manual_attestation.not_logged_in_required:
            flags.append("login_required_risk")
    return sorted(set(flags))
