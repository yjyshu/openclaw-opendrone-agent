"""Command-line entrypoint for OpenDrone Agent."""

from __future__ import annotations

import argparse
import sys

from .mission import MissionError, load_mission, render_plan
from .specs import (
    SpecError,
    load_hardware_profile,
    load_module_manifest,
    render_hardware_summary,
    render_module_summary,
)


COMMANDS = {"mission", "validate-module", "validate-profile"}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="OpenClaw OpenDrone Agent")
    subparsers = parser.add_subparsers(dest="command")

    mission_parser = subparsers.add_parser("mission", help="Validate a mission file")
    mission_parser.add_argument("mission", help="Path to a mission JSON file")
    mission_parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Validate the mission and print the planned actions",
    )

    module_parser = subparsers.add_parser(
        "validate-module",
        help="Validate an OpenDrone module manifest",
    )
    module_parser.add_argument("manifest", help="Path to opendrone.module.json")

    profile_parser = subparsers.add_parser(
        "validate-profile",
        help="Validate an OpenDrone hardware profile",
    )
    profile_parser.add_argument("profile", help="Path to a hardware profile JSON file")

    return parser


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] not in COMMANDS and not argv[0].startswith("-"):
        argv.insert(0, "mission")

    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "validate-module":
        try:
            manifest = load_module_manifest(args.manifest)
        except (OSError, SpecError) as error:
            print(f"error: {error}", file=sys.stderr)
            return 2
        print(render_module_summary(manifest))
        return 0

    if args.command == "validate-profile":
        try:
            profile = load_hardware_profile(args.profile)
        except (OSError, SpecError) as error:
            print(f"error: {error}", file=sys.stderr)
            return 2
        print(render_hardware_summary(profile))
        return 0

    try:
        mission = load_mission(args.mission)
    except (OSError, MissionError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2

    if args.dry_run:
        print(render_plan(mission))
        return 0

    print("Mission is valid. Execution bridge is not enabled yet.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
