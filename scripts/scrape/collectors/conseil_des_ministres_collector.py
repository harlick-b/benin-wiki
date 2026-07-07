from __future__ import annotations

from scripts.scrape.collectors.official_web_collector import collect_official_targets
from scripts.scrape.shared.models import CollectorContext, CaptureCandidate


def collect(context: CollectorContext) -> list[CaptureCandidate]:
    return collect_official_targets(context, "conseil_des_ministres_collector", "official_web")
