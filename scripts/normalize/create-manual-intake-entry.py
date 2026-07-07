#!/usr/bin/env python3
"""Create a manual intake draft from explicit command-line fields only."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


SOURCE_TYPES = ["link", "social_post", "screenshot", "pdf", "internal_note", "other"]
PLATFORMS = ["facebook", "x", "linkedin", "website", "official_web", "pdf", "internal", "other"]
SOURCE_CLASSIFICATIONS = [
    "PUBLIC_SOURCE",
    "EARLY_SIGNAL",
    "INTERNAL_CONTEXT",
    "INTERNAL_ANALYSIS",
    "CONFIDENTIAL_CACTUCE",
    "RESTRICTED",
]
SENSITIVITIES = ["PUBLIC", "INTERNAL_ANALYSIS", "CONFIDENTIAL_CACTUCE", "RESTRICTED"]
VERIFICATION_STATUSES = ["pending", "partially_verified", "verified", "outdated", "rejected"]
ACTIONS = [
    "archive",
    "monitor",
    "verify",
    "create_opportunity",
    "prepare_article",
    "prepare_proposal_note",
    "ignore",
]


def split_csv(value: str) -> list[str]:
    if not value:
        return []
    return [item.strip() for item in value.split(",") if item.strip()]


def parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Create a manual intake JSON draft. Does not inspect, summarize, or classify source content."
    )
    parser.add_argument("--id", required=True)
    parser.add_argument("--raw-path", required=True)
    parser.add_argument("--source-type", required=True, choices=SOURCE_TYPES)
    parser.add_argument("--platform", default="", choices=["", *PLATFORMS])
    parser.add_argument("--source-url", default="")
    parser.add_argument("--date-collected", default="")
    parser.add_argument("--date-published", default="")
    parser.add_argument("--actor-ids", default="", help="Comma-separated actor IDs")
    parser.add_argument("--person-ids", default="", help="Comma-separated person IDs")
    parser.add_argument("--sector-ids", default="", help="Comma-separated sector IDs")
    parser.add_argument("--source-classification", default="", choices=["", *SOURCE_CLASSIFICATIONS])
    parser.add_argument("--sensitivity", default="", choices=["", *SENSITIVITIES])
    parser.add_argument("--verification-status", default="pending", choices=VERIFICATION_STATUSES)
    parser.add_argument("--extracted-signal-id", default="")
    parser.add_argument("--recommended-action", required=True, choices=ACTIONS)
    parser.add_argument("--notes", default="")
    parser.add_argument("--output", default="", help="Optional path to write the draft JSON")
    return parser


def main() -> int:
    args = parser().parse_args()
    entry = {
        "id": args.id,
        "raw_path": args.raw_path,
        "source_type": args.source_type,
        "platform": args.platform,
        "source_url": args.source_url,
        "date_collected": args.date_collected,
        "date_published": args.date_published,
        "actor_ids": split_csv(args.actor_ids),
        "person_ids": split_csv(args.person_ids),
        "sector_ids": split_csv(args.sector_ids),
        "source_classification": args.source_classification,
        "sensitivity": args.sensitivity,
        "verification_status": args.verification_status,
        "extracted_signal_id": args.extracted_signal_id,
        "recommended_action": args.recommended_action,
        "notes": args.notes,
    }

    rendered = json.dumps(entry, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        path = Path(args.output)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
