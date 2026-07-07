from __future__ import annotations

from .json_io import read_json
from .paths import COLLECTOR_TARGETS_PATH


def load_enabled_targets(collector_id: str) -> list[dict[str, object]]:
    registry = read_json(COLLECTOR_TARGETS_PATH, {"items": []})
    targets = []
    for item in registry.get("items", []):
        if item.get("collector_id") != collector_id:
            continue
        if not item.get("enabled", False):
            continue
        if item.get("approval_status") != "approved":
            continue
        targets.append(item)
    return targets
