# Platform Blueprint

OpenDrone should be an open module platform for DIY drones, not a replacement
for PX4, ArduPilot, ROS 2, MAVLink, or ground-control software.

The goal is similar to a lightweight app engine:

- Hardware makers publish reusable drone hardware profiles.
- Developers publish mission, vision, connector, and UI modules.
- OpenClaw calls the OpenDrone Agent through a stable task interface.
- The agent validates safety policy before any command reaches the vehicle.

## Layer Model

```text
OpenClaw agents and user apps
  -> OpenDrone module runtime
  -> Mission planner, safety policy, and app registry
  -> MAVSDK, MAVLink, ROS 2, or vendor SDK adapters
  -> PX4, ArduPilot, or vendor autopilot
  -> DIY drone hardware
```

## Platform Parts

| Part | Purpose | Examples |
| --- | --- | --- |
| Hardware profile | Describes one buildable drone kit | F450 + Pixhawk + Raspberry Pi 4B |
| Module manifest | Declares a reusable app module | Warehouse inspection, QR landing |
| Capability registry | Lists what a vehicle can safely do | capture, waypoint, return-to-launch |
| Safety policy | Blocks unsafe missions before execution | human confirmation for takeoff |
| Adapter | Talks to a flight or camera stack | MAVSDK, MAVLink, ROS 2, RTSP |
| OpenClaw bridge | Exposes drone tasks as OpenClaw tools | inspect area, capture asset, report |
| Console | Human review, approve, abort, and report UI | iPhone web console |

## Module Types

| Type | Role |
| --- | --- |
| `mission` | Turns a business task into waypoints and actions |
| `vision` | Runs detection, OCR, QR, Aruco, damage, or inventory checks |
| `connector` | Syncs reports to ERP, CRM, storage, or work-order systems |
| `adapter` | Adds support for MAVSDK, ROS 2, cameras, telemetry, or vendor SDKs |
| `console` | Adds mobile or web UI panels |
| `hardware` | Publishes a reference build and validation checklist |

## DIY Flow

1. Pick a hardware profile.
2. Flash the autopilot with PX4 or ArduPilot.
3. Install OpenDrone Agent on the companion computer.
4. Register the vehicle with OpenClaw.
5. Install modules such as warehouse inspection or QR landing.
6. Run simulator checks.
7. Run propeller-off bench checks.
8. Run supervised real-world flights.

## Product Boundary

OpenDrone owns the mission layer. It should never own low-level stabilization,
motor mixing, battery failsafe, or manual RC takeover. Those belong to proven
autopilot and ground-control stacks.

