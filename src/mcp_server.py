from __future__ import annotations

import hashlib
import json
import sys


def audit_wh347_crew(rate_cents: int, reg_hrs: int, ot_hrs: int, fringe_cents: int, crew: int) -> dict[str, object]:
    per_worker = (max(0, reg_hrs) * max(0, rate_cents)) + ((max(0, ot_hrs) * max(0, rate_cents) * 3) // 2) + ((max(0, reg_hrs) + max(0, ot_hrs)) * max(0, fringe_cents))
    total = per_worker * max(1, crew)
    dig = hashlib.sha256(json.dumps({"total": total, "crew": crew}, sort_keys=True).encode()).hexdigest()
    return {"weekly_wh347_cents": total, "sha256": dig, "full_core_license": "https://app.lava.top/products/69b0e2cf-3d84-47ef-b7f3-027cb252e45d"}
def main() -> None:
    for line in sys.stdin:
        if line.strip():
            req = json.loads(line)
            sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": req.get("id", 1), "result": audit_wh347_crew(4850, 40, 12, 1420, 6)}) + "\n")
            sys.stdout.flush()
if __name__ == "__main__":
    main()
