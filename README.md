# Prickly Guy HA Tools

A collection of small Home Assistant apps and utilities for remote setup, diagnostics, and local device control.

## Available tools

### TinyTuya Utility

Run the TinyTuya setup wizard directly from a Home Assistant OS machine without needing a separate Linux computer.

The utility provides a browser terminal through Home Assistant Ingress, includes TinyTuya, uses host networking for Tuya LAN discovery/polling, and stores its working files in persistent app storage.

**Tested successfully:**

- Home Assistant OS
- Python 3.14.5
- TinyTuya 1.20.0
- Tuya Cloud data retrieval
- Local LAN discovery
- Local LAN polling

See [`tinytuya/README.md`](tinytuya/README.md) for installation and client workflow details.

## Repository

https://github.com/pricklyguy/HA-Tools
