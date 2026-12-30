"""Bundle public inputs and public practice targets for offline play."""

import json

from play import CASES, DATA, load

base = DATA.parent
payload = {
    k: {
        "store": load(DATA / k / "store.json"),
        "targets": load(DATA / k / "labels.json"),
    }
    for k in CASES
}
html = (base / "tools/play.html").read_text()
(base / "play.html").write_text(
    html.replace("/*PAYLOAD*/null", json.dumps(payload, separators=(",", ":")))
)
