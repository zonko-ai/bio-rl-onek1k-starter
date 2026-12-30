"""Materialize standalone Harbor folders without links to private assets."""

import json
from pathlib import Path

root = Path(__file__).resolve().parent
templates = root / "tools/templates"
image = "FROM python:3.12-slim-bookworm\nENV PYTHONDONTWRITEBYTECODE=1\n"
titles = {
    "tight-budget": "Tight budget",
    "period-check": "Period check",
    "price-shock": "Price shock",
}


def build(case):
    base = root / "tasks" / case
    data = root / "data" / case

    def put(path, contents, executable=False):
        target = base / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(contents)
        target.chmod(0o755 if executable else 0o644)

    def get(name):
        return (templates / name).read_text()

    credit = json.loads((data / "store.json").read_text())["budget"]
    put("task.toml", get("task.toml").replace("CASE", case))
    put(
        "instruction.md",
        get("instruction.md")
        .replace("TITLE", titles[case])
        .replace("CREDITS", str(credit)),
    )
    put("environment/docker-compose.yaml", get("docker-compose.yaml"))
    put("environment/lab", get("lab"), True)
    put(
        "environment/agent.Dockerfile",
        image
        + """WORKDIR /workspace
COPY --chmod=755 lab /usr/local/bin/lab
CMD ["sleep", "infinity"]
""",
    )
    put(
        "environment/Dockerfile",
        image
        + """WORKDIR /opt/shop
COPY server.py market.py store.json ./
CMD ["python", "server.py"]
""",
    )
    put("environment/store.json", (data / "store.json").read_text())
    put("environment/server.py", get("server.py"))
    for sub in ("environment", "tests"):
        put(sub + "/market.py", (root / "src/market.py").read_text())
    put("solution/policy.py", (root / "src/policy.py").read_text())
    put("solution/run_policy.py", get("run_policy.py"))
    put(
        "solution/solve.sh",
        '#!/bin/sh\nset -eu\npython3 "$(dirname "$0")/run_policy.py"\n',
        True,
    )
    put(
        "tests/Dockerfile",
        image
        + """RUN mkdir -p /logs/verifier /opt/shop
COPY verify.py market.py labels.json case.txt test.sh /tests/
RUN chmod +x /tests/test.sh
CMD ["/tests/test.sh"]
""",
    )
    put("tests/labels.json", (data / "labels.json").read_text())
    put("tests/case.txt", case + "\n")
    put("tests/test.sh", "#!/bin/sh\nset -eu\npython3 /tests/verify.py\n", True)
    put("tests/verify.py", get("verify.py"))


if __name__ == "__main__":
    for case in titles:
        build(case)
