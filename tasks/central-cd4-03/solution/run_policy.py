import json
import subprocess
from pathlib import Path

from policy import order, suggest


def lab(*args):
    return json.loads(subprocess.check_output(["lab", *args]))


ids = order(lab("catalogue"), lab("status")["remaining"])
rows = lab("buy", *ids)
Path("report.json").write_text(json.dumps(suggest(rows)))
print(lab("submit", "report.json"))
