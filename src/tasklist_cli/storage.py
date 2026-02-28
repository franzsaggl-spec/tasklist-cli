from __future__ import annotations

import json
from pathlib import Path
from typing import Any, cast


def load_db(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {"tasks": []}

    raw = path.read_text().strip()
    if not raw:
        return {"tasks": []}

    try:
        data = cast(dict[str, Any], json.loads(raw))
    except json.JSONDecodeError:
        return {"tasks": []}

    if "tasks" not in data or not isinstance(data["tasks"], list):
        return {"tasks": []}
    return data


def save_db(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2))


def next_id(tasks: list[dict[str, Any]]) -> int:
    if not tasks:
        return 1
    return max(int(task["id"]) for task in tasks) + 1
