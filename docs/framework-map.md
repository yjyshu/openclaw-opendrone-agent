# Framework Map

OpenDrone is designed to integrate existing drone and robotics frameworks
instead of competing with them.

| Framework | Use In OpenDrone | Notes |
| --- | --- | --- |
| PX4 | Autopilot option | Good ROS 2 and offboard-control path |
| ArduPilot | Autopilot option | Mature vehicle support and companion-computer workflows |
| MAVLink | Vehicle messaging protocol | Common language between companion computer and flight controller |
| MAVSDK | Application SDK | Good first bridge for Python mission execution |
| ROS 2 | Robotics middleware | Useful for perception, autonomy, and multi-node systems |
| MAVROS | ROS bridge | Useful when using ROS with MAVLink autopilots |
| QGroundControl | Setup and manual operations | Keep for calibration, parameter setup, and safety checks |
| OpenHD | Digital video link option | Useful for open video transmission experiments |
| WebRTC / RTSP | Video transport options | Useful for iPhone/Web console streaming |
| Node-RED style flows | Visual automation inspiration | Useful later for no-code mission workflows |

## Recommended First Stack

```text
OpenClaw
  -> OpenDrone Agent
  -> MAVSDK Python
  -> MAVLink
  -> PX4 or ArduPilot
  -> Pixhawk-class flight controller
```

This stack is simple enough for DIY users and still leaves room for ROS 2,
computer vision, iPhone dashboards, and cloud reporting.

## Why Not Build A New Flight Stack

Flight control is safety-critical. PX4 and ArduPilot already provide the
stabilization, failsafe, calibration, parameter, and simulator ecosystem that a
DIY platform needs. OpenDrone should make those stacks easier to compose with
OpenClaw, not duplicate them.

## Reference Links

- PX4 documentation: https://docs.px4.io/
- ArduPilot developer docs: https://ardupilot.org/dev/
- MAVLink guide: https://mavlink.io/
- MAVSDK docs: https://mavsdk.mavlink.io/
- ROS 2 docs: https://docs.ros.org/
- QGroundControl docs: https://docs.qgroundcontrol.com/
- OpenHD: https://openhd.gitbook.io/open-hd/

