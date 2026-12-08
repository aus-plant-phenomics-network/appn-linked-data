#!/usr/bin/env python3

"""Assertions on the issue log written by `vocabulariser.py`.

The log only exists after the vocabularies have been generated, so these tests
are skipped unless `APPN_VOCABULARY_ISSUE_LOG` points at it. The Generate
Vocabularies workflow sets the variable; to run them locally:

    python src/appn_linked_data/vocabulariser.py
    APPN_VOCABULARY_ISSUE_LOG=build/vocabulary/issues.json pytest tests/test_vocabulary_issues.py
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

import pytest

from appn_linked_data import LinkedDataSettings
from appn_linked_data.ld_issue import IssueType

ISSUE_LOG_VARIABLE = "APPN_VOCABULARY_ISSUE_LOG"

BLOCKING_LEVELS = {"WARNING", "ERROR", "CRITICAL"}

# Warnings the parser has already resolved by restoring the published terms
# ("no intervention is required"). They are reported to the reviewer but do
# not block the vocabulary.
SELF_HEALING_ISSUES = {
    IssueType.MISSING_INSTANCE.name,
    IssueType.MISSING_INSTANCE_TYPE.name,
}

NODE_IDS = sorted(LinkedDataSettings().get_organisations().keys())

pytestmark = pytest.mark.skipif(
    ISSUE_LOG_VARIABLE not in os.environ,
    reason=f"{ISSUE_LOG_VARIABLE} is not set - vocabularies were not generated in this run",
)


@pytest.fixture(scope="module")
def issue_log() -> dict[str, list[dict[str, Any]]]:
    """Issues logged for each node, keyed by node id."""
    issue_log_path = Path(os.environ[ISSUE_LOG_VARIABLE])
    assert issue_log_path.exists(), f"Issue log {issue_log_path} was not generated"
    with issue_log_path.open() as issue_log_file:
        nodes: dict[str, list[dict[str, Any]]] = json.load(issue_log_file)["nodes"]
    return nodes


@pytest.mark.parametrize("node_id", NODE_IDS)
def test_vocabulary_was_generated(
    issue_log: dict[str, list[dict[str, Any]]], node_id: str
) -> None:
    assert node_id in issue_log, f"No vocabulary was generated for {node_id}"


@pytest.mark.parametrize("node_id", NODE_IDS)
def test_no_warnings_or_errors(
    issue_log: dict[str, list[dict[str, Any]]], node_id: str
) -> None:
    blocking = [
        f"{issue['level']} {issue['issue_type']}: {issue['message']}"
        for issue in issue_log.get(node_id, [])
        if issue["level"] in BLOCKING_LEVELS
        and issue["issue_type"] not in SELF_HEALING_ISSUES
    ]
    assert not blocking, f"{node_id} vocabulary has issues:\n" + "\n".join(blocking)
