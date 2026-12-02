# TinyTuya Utility

Discover Tuya devices and retrieve local keys from Home Assistant OS, without a separate computer.

## Quick start

1. In Home Assistant, go to Settings > Apps > App Store > Repositories.
2. Add https://github.com/pricklyguy/HA-Tools
3. Install TinyTuya Utility, start it, and open Web UI.
4. Choose **1. Scan local network** to find device IDs, IP addresses, product IDs where available, and protocol versions. No account required.
5. Choose **2. Cloud wizard** only if you need cloud device information or local keys and have developer credentials.
6. Stop the app when finished.

The menu also offers saved devices, saved keys (confirmation required), help, cleanup, advanced terminal, and build information.

## Which setup do I need?

- LAN discovery: no account. Does not recover unknown local keys.
- Tuya Local cloud-assisted setup: Smart Life or Tuya app user code and QR login. No developer account.
- TinyTuya cloud wizard: authorized Tuya developer project, Access ID, Access Secret and region. Not your Smart Life email/password.

## Recommended companion: Tuya Local

[Tuya Local](https://github.com/make-all/tuya-local) supports cloud-assisted and manual setup. For cloud-assisted setup, find the User Code in the phone app under Settings > Account and Security, enter it in Tuya Local, and scan the login QR code. For manual setup supply device ID, IP/hostname and local key; try auto protocol selection. Supported device profiles map datapoints to entities. This utility is independent of Tuya Local.

## Developer credentials for the wizard

Visit [Tuya Developer Platform](https://iot.tuya.com/). Create a cloud project in the matching data center, link the owner's Smart Life account via the project Devices section and QR code, and authorize IoT Core and Authorization services. In Project Overview locate Access ID (API key) and Access Secret (API secret). Supply those and the matching region when prompted; use a sample device ID or enter scan when requested. Portal labels and subscription requirements can change: see [upstream wizard instructions](https://github.com/jasonacox/tinytuya#setup-wizard---getting-local-keys).

## Advanced commands

```bash
python -m tinytuya scan
python -m tinytuya scan 50
python -m tinytuya wizard
python -m tinytuya version
```

## Storage and security

The app uses host networking for discovery and restricts the browser terminal to HA Ingress. It starts manually. Supported architectures: amd64 and aarch64. Silent devices or isolated VLANs may not appear in scans.

Working files in /data include tinytuya.json, devices.json, snapshot.json and tuya-raw.json. They may contain credentials and keys. The cleanup menu removes these named files after confirmation, not existing backups or terminal scrollback. Do not publish them. Stop or uninstall the app when finished. Export necessary information securely before uninstalling.

## Testing status

1.0.1 was tested on HA OS with TinyTuya 1.20.0, including cloud retrieval and LAN polling. Version 1.1.0 uses TinyTuya 1.21.2. DEV.1 and DEV.2 passed AMD64 HA OS acceptance testing on December 2, 2026, including Ingress, LAN discovery, saved-device display, wizard launch, help, cleanup confirmation and advanced terminal. Production 1.1.0 passed AMD64 startup, Ingress, discovery and cloud local-key retrieval on December 2, 2026; keys were retrieved for all but two unidentified devices. ARM64 runtime testing remains outstanding. See About for running versions and source checksums. Supervisor local builds may not expose Git metadata; unavailable Git identifiers are not guessed.
