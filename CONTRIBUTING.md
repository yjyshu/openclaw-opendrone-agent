# Contributing

Contributions are welcome when they improve safety, clarity, simulator support,
or OpenClaw integration.

Please keep pull requests focused. For flight behavior, include simulator
evidence and describe the safety boundary.

## Development

```bash
python3 -m unittest discover -s tests
python3 -m drone_agent.cli examples/warehouse_inspection.json --dry-run
```
