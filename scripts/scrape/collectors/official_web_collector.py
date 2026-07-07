from __future__ import annotations

import os
import time

from scripts.scrape.shared.http_client import HttpClient, HttpResponse
from scripts.scrape.shared.models import CaptureCandidate, CollectorContext
from scripts.scrape.shared.robots import allowed_by_content, robots_url_for


USER_AGENT = os.environ.get(
    "BENIN_WIKI_SCRAPER_USER_AGENT",
    "BeninGovWikiScraper/0.1 (+internal Cactuce research; contact: configure BENIN_WIKI_SCRAPER_USER_AGENT)",
)
TRANSIENT_STATUSES = {0, 408, 429, 500, 502, 503, 504}
NON_RETRY_STATUSES = {401, 403, 404}


def _extension(headers: dict[str, str]) -> str:
    content_type = headers.get("Content-Type", headers.get("content-type", "")).lower()
    if "html" in content_type:
        return "html"
    if "json" in content_type:
        return "json"
    if "pdf" in content_type:
        return "pdf"
    return "txt"


def _retry_fetch(client: HttpClient, url: str) -> HttpResponse:
    response = client.fetch(url)
    attempts = 0
    while response.status in TRANSIENT_STATUSES and attempts < 2:
        attempts += 1
        time.sleep(2**attempts)
        response = client.fetch(url)
    return response


def collect_official_targets(context: CollectorContext, collector_id: str, platform: str) -> list[CaptureCandidate]:
    client = HttpClient(USER_AGENT)
    candidates: list[CaptureCandidate] = []
    for target in context.targets[: context.limit]:
        url = str(target.get("url", ""))
        if not url:
            continue
        robots_required = bool(target.get("robots_required", True))
        if robots_required:
            robots_response = client.fetch(robots_url_for(url))
            decision = allowed_by_content(url, USER_AGENT, robots_response.body.decode("utf-8", errors="ignore"), robots_response.status)
            if not decision.allowed:
                candidates.append(
                    CaptureCandidate(
                        collector_id=collector_id,
                        source_url=url,
                        canonical_url=url,
                        platform=platform,
                        source_type=str(target.get("source_type", "") or "official_website"),
                        capture_method="http",
                        storage_profile="blocked",
                        source_classification="PUBLIC_SOURCE",
                        sensitivity="PUBLIC",
                        verification_status="rejected",
                        public_reuse="forbidden_until_publicly_verified",
                        policy_flags=["robots_disallow", "blocked"],
                        error_code="robots_disallow",
                        error_message=decision.reason,
                    )
                )
                continue

        response = _retry_fetch(client, url)
        flags: list[str] = []
        storage_profile = str(target.get("storage_profile", "") or "full_raw_allowed")
        verification_status = "pending"
        public_reuse = "allowed_with_review"
        error_code = ""
        error_message = ""
        if response.status in NON_RETRY_STATUSES:
            storage_profile = "blocked"
            verification_status = "rejected"
            public_reuse = "forbidden_until_publicly_verified"
            flags.extend(["blocked", f"http_{response.status}"])
            error_code = f"http_{response.status}"
            error_message = "non-retryable HTTP status"
        elif response.status in TRANSIENT_STATUSES:
            storage_profile = "blocked"
            verification_status = "pending"
            public_reuse = "forbidden_until_publicly_verified"
            flags.extend(["blocked", "transient_fetch_failure"])
            error_code = "transient_fetch_failure"
            error_message = f"HTTP status {response.status}"

        candidates.append(
            CaptureCandidate(
                collector_id=collector_id,
                source_url=url,
                canonical_url=response.url or url,
                platform=platform,
                source_type=str(target.get("source_type", "") or "official_website"),
                capture_method="http",
                storage_profile=storage_profile,
                source_classification="PUBLIC_SOURCE",
                sensitivity="PUBLIC",
                verification_status=verification_status,
                public_reuse=public_reuse,
                content_bytes=response.body,
                normalized_text=response.body.decode("utf-8", errors="ignore"),
                file_extension=_extension(response.headers),
                title=str(target.get("title", "") or url),
                publisher=str(target.get("publisher", "")),
                linked_actor_ids=list(target.get("linked_actor_ids", [])),
                http_status=response.status,
                headers=response.headers,
                policy_flags=flags,
                priority=str(target.get("priority", "") or "medium"),
                recommended_action=str(target.get("recommended_action", "") or "verify"),
                error_code=error_code,
                error_message=error_message,
            )
        )
    return candidates


def collect(context: CollectorContext) -> list[CaptureCandidate]:
    return collect_official_targets(context, "official_web_collector", "official_web")
