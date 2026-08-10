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

### Recommended companion: Tuya Local

After obtaining the required local Tuya device information with TinyTuya, the **Tuya Local** Home Assistant integration is a natural next step for local device control and configuration.

Tuya Local maintains device configuration files that map Tuya data points (DPs) to Home Assistant entities, and its recent releases include continued protocol 3.4/3.5 support and local device discovery improvements. The TinyTuya Utility is not affiliated with or endorsed by the Tuya Local project; this is simply a recommended companion workflow.

[Tuya Local — make-all/tuya-local](https://github.com/make-all/tuya-local)

See [`tinytuya/README.md`](tinytuya/README.md) for installation and client workflow details.

## Repository

[https://github.com/pricklyguy/HA-Tools](https://github.com/pricklyguy/HA-Tools)
