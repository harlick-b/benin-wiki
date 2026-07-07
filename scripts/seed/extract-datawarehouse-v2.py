#!/usr/bin/env python3
"""Extract the Benin digital ecosystem seed graph from datawarehouse_v2.html."""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any


SOURCE_PATH = Path("raw/internal/seed-maps/datawarehouse_v2.html")
NODES_PATH = Path("data/seed/benin-digital-actors.nodes.json")
LINKS_PATH = Path("data/seed/benin-digital-actors.links.json")
ACTORS_PATH = Path("data/normalized/actors.seed.json")
RELATIONSHIPS_PATH = Path("data/normalized/relationships.seed.json")
GRAPH_PAGE_PATH = Path("wiki/graphs/benin-digital-ecosystem.md")
SEED_INDEX_PATH = Path("wiki/00-index/seed-map-index.md")

NODE_TYPE_MAP = {
    "ministere": "ministry",
    "agence": "agency",
    "direction": "direction",
    "societe": "strategic_company",
    "incubateur": "innovation_ecosystem",
    "projet": "project",
    "hub_societe": "graph_group",
    "hub_incubateur": "graph_group",
}

RELATIONSHIP_TYPE_MAP = {
    "tutelle": "oversight_or_supervision_seed",
    "direction": "direction_link_seed",
    "execute": "execution_or_involvement_seed",
    "groupe": "graph_grouping_seed",
}

SEED_METADATA = {
    "verification_status": "pending",
    "public_verification_status": "pending",
    "internal_authority_status": "accepted_current_by_project_owner",
    "source_classification": "INTERNAL_CONTEXT",
    "sensitivity": "INTERNAL_ANALYSIS",
    "public_reuse": "forbidden_until_verified",
    "created_from": str(SOURCE_PATH),
}


class ExtractionError(Exception):
    """Raised when the seed graph cannot be safely extracted."""


def extract_balanced_object(text: str, assignment_name: str = "G") -> str:
    match = re.search(rf"\bconst\s+{re.escape(assignment_name)}\s*=", text)
    if not match:
        raise ExtractionError(f"Could not locate `const {assignment_name} =` assignment")

    start = text.find("{", match.end())
    if start == -1:
        raise ExtractionError(f"Could not locate opening brace for `{assignment_name}` object")

    depth = 0
    in_string = False
    escape = False
    quote = ""

    for index in range(start, len(text)):
        char = text[index]

        if in_string:
            if escape:
                escape = False
            elif char == "\\":
                escape = True
            elif char == quote:
                in_string = False
            continue

        if char in ("'", '"'):
            in_string = True
            quote = char
            continue

        if char == "{":
            depth += 1
        elif char == "}":
            depth -= 1
            if depth == 0:
                return text[start : index + 1]

    raise ExtractionError(f"Could not find balanced closing brace for `{assignment_name}` object")


def load_graph() -> dict[str, Any]:
    if not SOURCE_PATH.exists():
        raise ExtractionError(f"Input file not found: {SOURCE_PATH}")

    text = SOURCE_PATH.read_text(encoding="utf-8")
    graph_json = extract_balanced_object(text)

    try:
        graph = json.loads(graph_json)
    except json.JSONDecodeError as exc:
        raise ExtractionError(f"Embedded graph object is not valid JSON: {exc}") from exc

    if not isinstance(graph.get("nodes"), list) or not isinstance(graph.get("links"), list):
        raise ExtractionError("Graph object must contain list fields `nodes` and `links`")

    return graph


def display_label(label: str) -> str:
    """Derive a conservative display label without mutating the original label."""
    value = label.strip()
    value = re.sub(r"\s*\(très[^)]*\)\s*$", "", value, flags=re.IGNORECASE)
    return value


def quality_report(nodes: list[dict[str, Any]], links: list[dict[str, Any]]) -> dict[str, Any]:
    ids = [node.get("id") for node in nodes]
    id_set = set(ids)
    labels = [node.get("label") for node in nodes]
    node_types = Counter(node.get("type") for node in nodes)
    relationship_types = Counter(link.get("type") for link in links)

    return {
        "node_count": len(nodes),
        "link_count": len(links),
        "entity_types_found": dict(sorted(node_types.items())),
        "relationship_types_found": dict(sorted(relationship_types.items())),
        "duplicate_ids": sorted(item for item, count in Counter(ids).items() if count > 1),
        "duplicate_labels": sorted(item for item, count in Counter(labels).items() if item and count > 1),
        "missing_labels": sorted(node.get("id") for node in nodes if not node.get("label")),
        "unknown_types": sorted(t for t in node_types if t not in NODE_TYPE_MAP),
        "unknown_relationship_types": sorted(t for t in relationship_types if t not in RELATIONSHIP_TYPE_MAP),
        "broken_references": [
            {
                "source": link.get("source"),
                "target": link.get("target"),
                "type": link.get("type"),
            }
            for link in links
            if link.get("source") not in id_set or link.get("target") not in id_set
        ],
        "asin_matches": [
            {
                "id": node.get("id"),
                "label": node.get("label"),
                "type": node.get("type"),
            }
            for node in nodes
            if "ASIN" in str(node.get("id", "")).upper()
            or "ASIN" in str(node.get("label", "")).upper()
        ],
    }


def fail_on_quality_errors(report: dict[str, Any]) -> None:
    failures = []
    for key in (
        "duplicate_ids",
        "missing_labels",
        "unknown_types",
        "unknown_relationship_types",
        "broken_references",
    ):
        if report[key]:
            failures.append(f"{key}: {report[key]}")

    if not report["asin_matches"]:
        failures.append("asin_matches: ASIN was not detected")

    if failures:
        raise ExtractionError("Quality checks failed:\n- " + "\n- ".join(failures))


def normalize_nodes(nodes: list[dict[str, Any]]) -> list[dict[str, Any]]:
    normalized = []
    for node in nodes:
        original_type = node["type"]
        original_label = node["label"]
        record = {
            "original_id": node["id"],
            "original_label": original_label,
            "display_label": display_label(original_label),
            "original_type": original_type,
            "normalized_entity_type": NODE_TYPE_MAP[original_type],
            "original_attributes": {k: v for k, v in node.items() if k not in {"id", "label", "type"}},
            **SEED_METADATA,
        }

        if "ASIN" in node["id"].upper() or "ASIN" in original_label.upper():
            record["priority_level"] = "critical"
            record["priority_basis"] = "internal_cactuce_strategy"

        normalized.append(record)
    return normalized


def normalize_links(links: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [
        {
            "source_actor_id": link["source"],
            "target_actor_id": link["target"],
            "relationship_type": RELATIONSHIP_TYPE_MAP[link["type"]],
            "original_relationship_type": link["type"],
            **SEED_METADATA,
        }
        for link in links
    ]


def ensure_normalized_metadata(records: list[dict[str, Any]], kind: str) -> None:
    required = {
        "verification_status",
        "public_verification_status",
        "internal_authority_status",
        "source_classification",
        "sensitivity",
        "public_reuse",
        "created_from",
    }
    missing = [
        {"kind": kind, "index": index, "missing": sorted(required - set(record))}
        for index, record in enumerate(records)
        if required - set(record)
    ]
    if missing:
        raise ExtractionError(f"Missing normalized metadata: {missing}")


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def graph_page(report: dict[str, Any]) -> str:
    asin = report["asin_matches"][0]
    return f"""---
id: benin-digital-ecosystem-seed-graph
title: Benin Digital Ecosystem Seed Graph
entity_type: graph
country: Benin
source_classification: INTERNAL_CONTEXT
sensitivity: INTERNAL_ANALYSIS
verification_status: pending
internal_authority_status: accepted_current_by_project_owner
public_verification_status: pending
created_from: {SOURCE_PATH}
created_at:
updated_at:
public_reuse: forbidden_until_verified
---

# Benin Digital Ecosystem Seed Graph

## Summary

This page summarizes the extracted seed graph from `datawarehouse_v2.html`.

The seed file is internal authoritative context for Cactuce work. It is not public verified evidence. All derived actors, projects, groups, and links remain pending public verification.

## Extraction Counts

- Nodes: {report["node_count"]}
- Links: {report["link_count"]}

## Entity Types Found

{format_counts(report["entity_types_found"])}

## Relationship Types Found

{format_counts(report["relationship_types_found"])}

## ASIN Detection

ASIN was detected in the seed graph:

- Original ID: `{asin["id"]}`
- Original label: {asin["label"]}
- Original type: `{asin["type"]}`
- Internal priority: `critical`
- Priority basis: `internal_cactuce_strategy`
- Public verification: `pending`

## Quality Check Summary

- Duplicate IDs: {len(report["duplicate_ids"])}
- Duplicate labels: {len(report["duplicate_labels"])}
- Missing labels: {len(report["missing_labels"])}
- Broken references: {len(report["broken_references"])}
- Unknown node types: {len(report["unknown_types"])}
- Unknown relationship types: {len(report["unknown_relationship_types"])}

## Public Reuse Rule

No seed-only claim from this graph can be reused publicly until it has evidence-backed public verification.

## Generated Files

- `data/seed/benin-digital-actors.nodes.json`
- `data/seed/benin-digital-actors.links.json`
- `data/normalized/actors.seed.json`
- `data/normalized/relationships.seed.json`
- `wiki/00-index/seed-map-index.md`
"""


def seed_index_page(report: dict[str, Any]) -> str:
    return f"""---
id: seed-map-index
title: Seed Map Index
entity_type: index
country: Benin
source_classification: INTERNAL_CONTEXT
sensitivity: INTERNAL_ANALYSIS
verification_status: pending
internal_authority_status: accepted_current_by_project_owner
public_verification_status: pending
created_from: {SOURCE_PATH}
created_at:
updated_at:
public_reuse: forbidden_until_verified
---

# Seed Map Index

## Source

- `raw/internal/seed-maps/datawarehouse_v2.html`

## Status

The seed map is internal authoritative truth for Cactuce work, but it is not public verified evidence. Public verification remains pending for every extracted actor, project, field, and relationship.

## Extracted Outputs

- [Benin Digital Ecosystem Seed Graph](../graphs/benin-digital-ecosystem.md)
- `data/seed/benin-digital-actors.nodes.json`
- `data/seed/benin-digital-actors.links.json`
- `data/normalized/actors.seed.json`
- `data/normalized/relationships.seed.json`

## Current Counts

- Nodes: {report["node_count"]}
- Links: {report["link_count"]}
- Duplicate labels: {len(report["duplicate_labels"])}

## Verification Tasks

- Verify official names for ministries, agencies, directions, companies, incubators, and projects.
- Verify ministers, DSI, SG, tutelle, executant, project status, and project links before public reuse.
- Verify ASIN details through public or approved evidence before public claims.
- Convert seed fields into one-time fact assertions in a later verification phase.
"""


def format_counts(counts: dict[str, int]) -> str:
    return "\n".join(f"- `{key}`: {value}" for key, value in counts.items())


def write_markdown(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def main() -> int:
    try:
        graph = load_graph()
        nodes = graph["nodes"]
        links = graph["links"]
        report = quality_report(nodes, links)
        fail_on_quality_errors(report)

        normalized_nodes = normalize_nodes(nodes)
        normalized_links = normalize_links(links)
        ensure_normalized_metadata(normalized_nodes, "actor")
        ensure_normalized_metadata(normalized_links, "relationship")

        write_json(NODES_PATH, nodes)
        write_json(LINKS_PATH, links)
        write_json(ACTORS_PATH, normalized_nodes)
        write_json(RELATIONSHIPS_PATH, normalized_links)
        write_markdown(GRAPH_PAGE_PATH, graph_page(report))
        write_markdown(SEED_INDEX_PATH, seed_index_page(report))

        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0
    except ExtractionError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
