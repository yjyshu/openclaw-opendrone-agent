"""Mission validation for OpenDrone Agent."""

from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
from typing import Any


FLIGHT_TASKS = {"arm", "takeoff", "go_to", "land", "return_to_launch", "offboard"}
NON_FLIGHT_TASKS = {"capture", "analyze", "report", "wait"}
ALLOWED_TASKS = FLIGHT_TASKS | NON_FLIGHT_TASKS


class MissionError(ValueError):
    """Raised when a mission file is malformed or unsafe by policy."""


@dataclass(frozen=True)
class Mission:
    mission_id: str
    vehicle: str
    requires_human_confirm: bool
    tasks: list[dict[str, Any]]


def load_mission(path: str | Path) -> Mission:
    """Load and validate a mission JSON file."""

    mission_path = Path(path)
    with mission_path.open("r", encoding="utf-8") as mission_file:
        data = json.load(mission_file)
    return validate_mission(data)


def validate_mission(data: dict[str, Any]) -> Mission:
    """Validate mission shape and basic safety policy."""

    if not isinstance(data, dict):
        raise MissionError("mission must be a JSON object")

    mission_id = _required_string(data, "mission_id")
    vehicle = _required_string(data, "vehicle")

    requires_human_confirm = data.get("requires_human_confirm")
    if not isinstance(requires_human_confirm, bool):
        raise MissionError("requires_human_confirm must be true or false")

    tasks = data.get("tasks")
    if not isinstance(tasks, list) or not tasks:
        raise MissionError("tasks must be a non-empty list")

    normalized_tasks: list[dict[str, Any]] = []
    contains_flight_task = False
    for index, task in enumerate(tasks):
        if not isinstance(task, dict):
            raise MissionError(f"task {index} must be an object")
        task_type = task.get("type")
        if not isinstance(task_type, str) or task_type not in ALLOWED_TASKS:
            allowed = ", ".join(sorted(ALLOWED_TASKS))
            raise MissionError(f"task {index} type must be one of: {allowed}")
        if task_type in FLIGHT_TASKS:
            contains_flight_task = True
        normalized_tasks.append(dict(task))

    if contains_flight_task and not requires_human_confirm:
        raise MissionError("flight missions must require human confirmation")

    return Mission(
        mission_id=mission_id,
        vehicle=vehicle,
        requires_human_confirm=requires_human_confirm,
        tasks=normalized_tasks,
    )


def render_plan(mission: Mission) -> str:
    """Render a mission into a human-readable dry-run plan."""

    lines = [
        f"Mission: {mission.mission_id}",
        f"Vehicle: {mission.vehicle}",
        f"Human confirmation: {'required' if mission.requires_human_confirm else 'not required'}",
        "",
        "Plan:",
    ]

    for index, task in enumerate(mission.tasks, start=1):
        task_type = task["type"]
        detail = _task_detail(task)
        lines.append(f"{index}. {task_type}{detail}")

    return "\n".join(lines)


def _required_string(data: dict[str, Any], key: str) -> str:
    value = data.get(key)
    if not isinstance(value, str) or not value.strip():
        raise MissionError(f"{key} must be a non-empty string")
    return value.strip()


def _task_detail(task: dict[str, Any]) -> str:
    detail_keys = [key for key in sorted(task) if key != "type"]
    if not detail_keys:
        return ""
    details = ", ".join(f"{key}={task[key]!r}" for key in detail_keys)
    return f" ({details})"

