from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
DATA_ROOT = ROOT / "data"
REGISTRY_ROOT = DATA_ROOT / "registries"
RAW_SNAPSHOT_ROOT = ROOT / "raw" / "web-snapshots"
RUN_LOG_PATH = RAW_SNAPSHOT_ROOT / "_logs" / "collector-runs.jsonl"
SOURCE_REGISTRY_PATH = REGISTRY_ROOT / "source-registry.json"
REVIEW_QUEUE_PATH = REGISTRY_ROOT / "review-queue.json"
COLLECTOR_TARGETS_PATH = REGISTRY_ROOT / "collector-targets.json"
WIKI_ROOT = ROOT / "wiki"
