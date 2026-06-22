# Architecture

OpenDrone Agent sits above the flight stack.

```text
OpenClaw
  -> OpenDrone Agent
  -> Mission validator and human confirmation
  -> MAVSDK, MAVLink, ROS 2, or vendor SDK bridge
  -> PX4, ArduPilot, or vendor autopilot
  -> Drone hardware
```

For the wider DIY platform direction, see:

- [Platform blueprint](platform-blueprint.md)
- [Framework map](framework-map.md)
- [Module system](module-system.md)
- [DIY platform roadmap](diy-platform-roadmap.md)

## Design Rules

- Keep flight stabilization inside a proven autopilot.
- Treat OpenClaw as a task planner and workflow agent.
- Treat OpenDrone Agent as the safety-aware mission bridge.
- Require human confirmation before real flight actions.
- Make simulator support a first-class target before hardware tests.

## Planned Bridges

- MAVSDK Python bridge
- ROS 2 action bridge
- PX4 SITL simulation runner
- ArduPilot SITL simulation runner
- Camera capture and report callback
- Web console for iPhone/Safari
