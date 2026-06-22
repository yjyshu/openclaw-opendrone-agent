# Module System

The OpenDrone module system is intentionally small. A module is a folder with an
`opendrone.module.json` manifest, optional code, optional assets, and optional
documentation.

## Manifest

```json
{
  "schema_version": "0.1",
  "id": "warehouse-inspection",
  "name": "Warehouse Inspection",
  "version": "0.1.0",
  "type": "mission",
  "entrypoint": "module.py",
  "capabilities": ["waypoint", "capture", "report"],
  "requires": {
    "autopilot": ["px4", "ardupilot"],
    "adapters": ["mavsdk"],
    "sensors": ["front_camera"]
  },
  "safety": {
    "requires_human_confirm": true,
    "max_altitude_m": 5,
    "indoor_ok": true,
    "outdoor_ok": false
  }
}
```

## Module Categories

- Mission modules create task plans.
- Vision modules analyze images or video.
- Connector modules send reports to business systems.
- Adapter modules connect hardware and protocols.
- Console modules add UI panels.
- Hardware modules publish repeatable DIY builds.

## Registry Direction

The first registry can be a Git repository with folders:

```text
registry/
  modules/
  hardware/
  adapters/
```

Later it can become a web marketplace with install, update, rating, and
compatibility checks.

## Install Direction

OpenDrone should eventually support:

```bash
opendrone module install warehouse-inspection
opendrone hardware use f450-rpi4-pixhawk
opendrone doctor
```

The current scaffold only validates manifests and hardware profiles.

