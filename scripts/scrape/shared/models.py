from __future__ import annotations

from dataclasses import dataclass, field


OFFICIAL_COLLECTORS = {
    "official_web_collector",
    "conseil_des_ministres_collector",
    "procurement_collector",
}

SOCIAL_COLLECTORS = {
    "facebook_collector",
    "x_collector",
    "linkedin_collector",
}


@dataclass(frozen=True)
class ManualAttestation:
    capture_basis: str
    no_private_data: bool
    not_logged_in_required: bool
    review_required_before_extraction: bool = True

    def to_dict(self) -> dict[str, object]:
        return {
            "capture_basis": self.capture_basis,
            "no_private_data": self.no_private_data,
            "not_logged_in_required": self.not_logged_in_required,
            "review_required_before_extraction": self.review_required_before_extraction,
        }


@dataclass(frozen=True)
class CaptureCandidate:
    collector_id: str
    source_url: str
    canonical_url: str
    platform: str
    source_type: str
    capture_method: str
    storage_profile: str
    source_classification: str
    sensitivity: str
    verification_status: str
    public_reuse: str
    content_bytes: bytes = b""
    normalized_text: str = ""
    file_extension: str = "txt"
    title: str = ""
    publisher: str = ""
    linked_actor_ids: list[str] = field(default_factory=list)
    linked_account_id: str = ""
    http_status: int | None = None
    headers: dict[str, str] = field(default_factory=dict)
    policy_flags: list[str] = field(default_factory=list)
    priority: str = "medium"
    recommended_action: str = "verify"
    manual_attestation: ManualAttestation | None = None
    error_code: str = ""
    error_message: str = ""


@dataclass(frozen=True)
class CollectorContext:
    mode: str
    limit: int
    dry_run: bool
    targets: list[dict[str, object]]
