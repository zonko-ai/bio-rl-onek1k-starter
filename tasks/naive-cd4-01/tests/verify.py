import json
from pathlib import Path

from market import grade, load

out = Path("/logs/verifier")
out.mkdir(parents=True, exist_ok=True)
receipt = load("/opt/shop/receipt.json")
if receipt["case"] != Path("/tests/case.txt").read_text().strip():
    raise ValueError("Receipt belongs to another case")
result = grade(receipt["claims"], load("/tests/labels.json"))
(out / "reward.txt").write_text(f"{result['reward']:.10f}\n")
(out / "reward.json").write_text(json.dumps({"reward": result["reward"]}))
(out / "details.json").write_text(json.dumps(result, indent=2))
