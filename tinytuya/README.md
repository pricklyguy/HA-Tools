# TinyTuya Utility

Run the TinyTuya setup wizard directly from a Home Assistant OS installation.

This app is intended as a temporary remote-support tool. It provides an authenticated browser terminal through Home Assistant Ingress, with TinyTuya preinstalled.

## What it does

- Runs TinyTuya 1.20.0.
- Supports Home Assistant OS `amd64` and `aarch64` systems.
- Uses host networking so TinyTuya can see Tuya devices on the local LAN when performing local discovery/polling.
- Stores TinyTuya output in the app's persistent `/data` directory.
- Exposes the terminal only through Home Assistant Ingress; no direct host port is published.

## Start the wizard

After installing and starting the app, click **Open Web UI**.

At the terminal prompt run:

```bash
python3 -m tinytuya wizard
```

TinyTuya's wizard will ask for the Tuya IoT credentials and a device ID, then can retrieve the device list and local keys. The current TinyTuya documentation also supports the equivalent `python -m tinytuya wizard` form.

The resulting files are normally:

- `tinytuya.json` — Tuya Cloud credentials/configuration
- `devices.json` — device IDs, local keys, mappings, and related device information

They will be in `/data` and survive an app restart.

## Security / cleanup

This app uses host networking because local Tuya discovery uses LAN traffic. Home Assistant rates host-network apps lower because of that additional access.

For client installations, the recommended workflow is:

1. Install the app.
2. Run the wizard.
3. Copy the required device information into the intended Home Assistant integration.
4. Stop the app.
5. Remove the app when it is no longer needed.

Treat `tinytuya.json` and `devices.json` as sensitive. Do not publish them or commit them to Git.
