"""OpenClaw adapter stubs.

The first production bridge should translate OpenClaw tool calls into validated
mission JSON, then pass the approved mission to a MAVSDK or ROS 2 executor.
"""

from __future__ import annotations

from typing import Any

from .mission import Mission, validate_mission


def mission_from_openclaw_request(request: dict[str, Any]) -> Mission:
    """Translate a minimal OpenClaw request into a mission object."""

    mission_data = {
        "mission_id": request.get("mission_id", "openclaw-generated-mission"),
        "vehicle": request.get("vehicle", "simulator"),
        "requires_human_confirm": True,
        "tasks": request.get("tasks", []),
    }
    return validate_mission(mission_data)

