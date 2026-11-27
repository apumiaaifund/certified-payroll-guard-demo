from __future__ import annotations

from src.mcp_server import audit_wh347_crew


def test_deep_wh347() -> None:
    r = audit_wh347_crew(4850, 40, 12, 1420, 6)
    assert r["weekly_wh347_cents"] == 2130840
