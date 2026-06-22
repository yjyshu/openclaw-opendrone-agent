"""Specification validation for OpenDrone modules and hardware profiles."""

from __future__ import annotations

import json
from pathlib import Path
import re
from typing import Any


MODULE_TYPES = {"mission", "vision", "connector", "adapter", "console", "hardware"}
PROFILE_REQUIRED_KEYS = {
    "schema_version",
    "id",
    "name",
    "autopilot",
    "companion_computer",
    "links",
    "capabilities",
    "safety",
}
MODULE_REQUIRED_KEYS = {
    "schema_version",
    "id",
    "name",
    "version",
    "type",
    "entrypoint",
    "capabilities",
    "requires",
    "safety",
}
ID_PATTERN = re.compile(r"^[a-z0-9][a-z0-9-]*$")


class SpecError(ValueError):
    """Raised when an OpenDrone manifest or profile is invalid."""


def load_module_manifest(path: str | Path) -> dict[str, Any]:
    """Load and validate an OpenDrone module manifest."""

    data = _load_json(path)
    validate_module_manifest(data)
    return data


def load_hardware_profile(path: str | Path) -> dict[str, Any]:
    """Load and validate an OpenDrone hardware profile."""

    data = _load_json(path)
    validate_hardware_profile(data)
    return data


def validate_module_manifest(data: dict[str, Any]) -> None:
    """Validate a module manifest against the lightweight local rules."""

    _validate_object(data, "module manifest")
    _validate_required(data, MODULE_REQUIRED_KEYS, "module manifest")
    _validate_id(data["id"], "module id")
    _validate_non_empty_string(data["name"], "module name")
    _validate_non_empty_string(data["version"], "module version")
    _validate_non_empty_string(data["entrypoint"], "module entrypoint")

    module_type = data["type"]
    if module_type not in MODULE_TYPES:
        allowed = ", ".join(sorted(MODULE_TYPES))
        raise SpecError(f"module type must be one of: {allowed}")

    _validate_string_list(data["capabilities"], "module capabilities")
    _validate_object(data["requires"], "module requires")
    _validate_object(data["safety"], "module safety")

    requires_confirm = data["safety"].get("requires_human_confirm")
    if requires_confirm is not None and not isinstance(requires_confirm, bool):
        raise SpecError("module safety.requires_human_confirm must be true or false")


def validate_hardware_profile(data: dict[str, Any]) -> None:
    """Validate a hardware profile against the lightweight local rules."""

    _validate_object(data, "hardware profile")
    _validate_required(data, PROFILE_REQUIRED_KEYS, "hardware profile")
    _validate_id(data["id"], "hardware profile id")
    _validate_non_empty_string(data["name"], "hardware profile name")
    _validate_object(data["autopilot"], "hardware profile autopilot")
    _validate_object(data["companion_computer"], "hardware profile companion_computer")
    _validate_object(data["links"], "hardware profile links")
    _validate_string_list(data["capabilities"], "hardware profile capabilities")
    _validate_object(data["safety"], "hardware profile safety")

    if data["safety"].get("manual_rc_required") is not True:
        raise SpecError("hardware profile safety.manual_rc_required must be true")


def render_module_summary(data: dict[str, Any]) -> str:
    """Render a compact module summary for CLI output."""

    capabilities = ", ".join(data["capabilities"])
    return "\n".join(
        [
            f"Module: {data['id']}",
            f"Name: {data['name']}",
            f"Type: {data['type']}",
            f"Version: {data['version']}",
            f"Capabilities: {capabilities}",
        ]
    )


def render_hardware_summary(data: dict[str, Any]) -> str:
    """Render a compact hardware profile summary for CLI output."""

    capabilities = ", ".join(data["capabilities"])
    firmware = data.get("autopilot", {}).get("firmware", [])
    firmware_text = ", ".join(firmware) if isinstance(firmware, list) else str(firmware)
    companion = data.get("companion_computer", {}).get("type", "unknown")
    return "\n".join(
        [
            f"Hardware profile: {data['id']}",
            f"Name: {data['name']}",
            f"Autopilot firmware: {firmware_text}",
            f"Companion computer: {companion}",
            f"Capabilities: {capabilities}",
        ]
    )


def _load_json(path: str | Path) -> dict[str, Any]:
    json_path = Path(path)
    with json_path.open("r", encoding="utf-8") as json_file:
        data = json.load(json_file)
    if not isinstance(data, dict):
        raise SpecError("spec file must contain a JSON object")
    return data


def _validate_object(value: Any, name: str) -> None:
    if not isinstance(value, dict):
        raise SpecError(f"{name} must be an object")


def _validate_required(data: dict[str, Any], required: set[str], name: str) -> None:
    missing = sorted(key for key in required if key not in data)
    if missing:
        raise SpecError(f"{name} is missing required keys: {', '.join(missing)}")


def _validate_id(value: Any, name: str) -> None:
    if not isinstance(value, str) or not ID_PATTERN.fullmatch(value):
        raise SpecError(f"{name} must use lowercase letters, numbers, and hyphens")


def _validate_non_empty_string(value: Any, name: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise SpecError(f"{name} must be a non-empty string")


def _validate_string_list(value: Any, name: str) -> None:
    if not isinstance(value, list) or not value:
        raise SpecError(f"{name} must be a non-empty list")
    for item in value:
        if not isinstance(item, str) or not item.strip():
            raise SpecError(f"{name} must contain only non-empty strings")

