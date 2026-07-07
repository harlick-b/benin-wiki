from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts.scrape.shared.models import CaptureCandidate, ManualAttestation
from scripts.scrape.shared.policy import PolicyError, enforce_candidate_policy, redact_headers, sanitize_url
from scripts.scrape.shared.runner import process_candidate
from scripts.scrape.shared.storage import assert_not_wiki_path


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


class ScrapeSharedTests(unittest.TestCase):
    def test_redacts_sensitive_headers_and_query_values(self) -> None:
        url = "https://example.bj/page?token=abc&utm_source=test&session_id=secret"
        self.assertEqual(
            sanitize_url(url),
            "https://example.bj/page?token=REDACTED&utm_source=test&session_id=REDACTED",
        )
        self.assertEqual(
            redact_headers(
                {
                    "Content-Type": "text/html",
                    "Authorization": "Bearer secret",
                    "X-Session-Id": "secret",
                    "ETag": "abc",
                }
            ),
            {
                "Content-Type": "text/html",
                "Authorization": "REDACTED",
                "X-Session-Id": "REDACTED",
                "ETag": "abc",
            },
        )

    def test_social_candidate_must_remain_early_signal(self) -> None:
        candidate = CaptureCandidate(
            collector_id="x_collector",
            source_url="https://x.com/example/status/1",
            canonical_url="https://x.com/example/status/1",
            platform="x",
            source_type="social_post",
            capture_method="approved_api",
            storage_profile="link_or_id_only",
            source_classification="PUBLIC_SOURCE",
            sensitivity="PUBLIC",
            verification_status="pending",
            public_reuse="allowed_with_review",
        )
        with self.assertRaises(PolicyError):
            enforce_candidate_policy(candidate)

    def test_process_candidate_writes_snapshot_registry_and_review_queue(self) -> None:
        with tempfile.TemporaryDirectory() as tempdir:
            root = Path(tempdir)
            registry_path = root / "data" / "registries" / "source-registry.json"
            queue_path = root / "data" / "registries" / "review-queue.json"
            raw_root = root / "raw" / "web-snapshots"
            wiki_root = root / "wiki"
            wiki_root.mkdir(parents=True)

            patches = [
                patch("scripts.scrape.shared.registry.SOURCE_REGISTRY_PATH", registry_path),
                patch("scripts.scrape.shared.review_queue.REVIEW_QUEUE_PATH", queue_path),
                patch("scripts.scrape.shared.storage.RAW_SNAPSHOT_ROOT", raw_root),
                patch("scripts.scrape.shared.storage.ROOT", root),
                patch("scripts.scrape.shared.storage.WIKI_ROOT", wiki_root),
                patch("scripts.scrape.shared.logging_utils.RUN_LOG_PATH", raw_root / "_logs" / "collector-runs.jsonl"),
            ]
            for patcher in patches:
                patcher.start()
                self.addCleanup(patcher.stop)

            candidate = CaptureCandidate(
                collector_id="manual_capture_collector",
                source_url="https://example.bj/source",
                canonical_url="https://example.bj/source",
                platform="website",
                source_type="manual_capture",
                capture_method="manual_capture",
                storage_profile="full_raw_allowed",
                source_classification="PUBLIC_SOURCE",
                sensitivity="PUBLIC",
                verification_status="pending",
                public_reuse="allowed_with_review",
                content_bytes=b"hello Benin",
                normalized_text="hello Benin",
                file_extension="txt",
                title="Manual source",
                manual_attestation=ManualAttestation(
                    capture_basis="public_no_login",
                    no_private_data=True,
                    not_logged_in_required=True,
                ),
            )

            first = process_candidate(candidate, dry_run=False)
            second = process_candidate(candidate, dry_run=False)

            self.assertEqual(first["change_status"], "new_source")
            self.assertEqual(second["change_status"], "unchanged")
            self.assertTrue((root / first["raw_path"]).exists())
            self.assertFalse(str(root / first["raw_path"]).startswith(str(wiki_root)))

            registry = read_json(registry_path)
            queue = read_json(queue_path)
            self.assertEqual(len(registry["items"]), 1)
            self.assertEqual(len(registry["items"][0]["snapshots"]), 1)
            self.assertEqual(len(queue["items"]), 1)
            self.assertEqual(queue["items"][0]["review_status"], "pending")
            self.assertTrue(queue["items"][0]["llm_allowed"])

    def test_storage_rejects_wiki_paths(self) -> None:
        with tempfile.TemporaryDirectory() as tempdir:
            root = Path(tempdir)
            wiki_root = root / "wiki"
            wiki_root.mkdir()
            with patch("scripts.scrape.shared.storage.WIKI_ROOT", wiki_root):
                with self.assertRaises(ValueError):
                    assert_not_wiki_path(wiki_root / "compiled.md")


if __name__ == "__main__":
    unittest.main()
