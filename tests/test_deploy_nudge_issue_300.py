"""Confirm the #300 deploy-nudge marker is present on the MCP entrypoint.

The live defect is Horizon serving a stale git SHA (confirmed via
``cypher_service_status`` → ``build_info.fastmcp_cloud_git_commit_sha``).
A unit test cannot move Horizon; it can only lock the in-repo lever the
fleet uses to force a clean rebuild — the deploy-nudge comment on
``server.py``. Without that marker a no-op PR has nothing durable to
point at, and a future cleanup can silently drop the bust.
"""

from __future__ import annotations

from pathlib import Path

SERVER_PY = Path(__file__).resolve().parents[1] / "src" / "cypher_mcp" / "server.py"


def test_deploy_nudge_marker_names_issue_300() -> None:
    head = SERVER_PY.read_text(encoding="utf-8").splitlines()[:8]
    blob = "\n".join(head)
    assert "deploy-nudge" in blob
    assert "#300" in blob
    assert "152bade" in blob
