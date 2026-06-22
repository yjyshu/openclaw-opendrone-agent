# OpenClaw OpenDrone Agent

OpenClaw OpenDrone Agent is an autonomous drone mission layer for OpenClaw.
It turns high-level tasks such as "inspect rack A3" or "capture roof damage"
into safe, reviewable drone missions that can later be executed through
MAVLink, MAVSDK, PX4, ArduPilot, ROS 2, or a vendor SDK.

The long-term goal is to become an open DIY drone platform: hardware profiles,
mission modules, vision modules, adapters, and OpenClaw tools that makers can
mix into their own drone builds.

This repository does not replace a flight controller. Attitude control,
failsafe logic, geofencing, return-to-home, and manual override must remain
inside a proven autopilot stack such as PX4 or ArduPilot.

## What This Repo Is For

- OpenClaw-compatible drone task planning
- Mission JSON validation and dry-run planning
- Vision inspection workflows
- iPhone/Web console integrations
- MAVLink/MAVSDK bridge experiments
- Report automation for ERP, CRM, and work-order systems
- DIY hardware profiles and module manifests
- A future module registry for community drone apps

## First Use Cases

- Warehouse shelf photo capture
- Factory and park inspection
- Construction progress records
- Solar roof and facility photo checks
- Remote sourcing or goods inspection
- Human-confirmed autonomous patrol demos

## Quick Start

Run the dry-run planner:

```bash
python3 -m drone_agent.cli examples/warehouse_inspection.json --dry-run
```

Validate a module manifest:

```bash
python3 -m drone_agent.cli validate-module examples/modules/warehouse-inspection/opendrone.module.json
```

Validate a hardware profile:

```bash
python3 -m drone_agent.cli validate-profile hardware/f450-rpi4-pixhawk.json
```

Run tests:

```bash
python3 -m unittest discover -s tests
```

## Repository Layout

```text
drone_agent/          Mission validation and OpenClaw adapter stubs
examples/             Example mission files
hardware/             DIY reference hardware profiles
schemas/              Draft JSON schemas for modules and hardware
docs/                 Architecture, safety, and roadmap notes
tests/                Unit tests
.github/workflows/    CI
```

## DIY Platform Docs

- [Platform blueprint](docs/platform-blueprint.md)
- [Framework map](docs/framework-map.md)
- [Module system](docs/module-system.md)
- [DIY platform roadmap](docs/diy-platform-roadmap.md)

## Safety Position

Every real flight workflow should include:

- Human confirmation before arming, takeoff, landing, or offboard control
- Manual RC takeover
- Geofence and altitude limits
- Battery and link-loss failsafes
- Ground tests and simulator tests before real flight
- Local regulation review before outdoor operation

## Status

Early scaffold. The first milestone is a working OpenClaw-to-MAVSDK bridge
that can validate a mission, request human confirmation, trigger photo capture,
and return an inspection report.
