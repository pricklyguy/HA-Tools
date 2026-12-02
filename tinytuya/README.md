# TinyTuya Utility

Run the TinyTuya setup wizard directly from a Home Assistant OS installation.

This app is intended as a temporary remote-support tool. It provides an authenticated browser terminal through Home Assistant Ingress, with TinyTuya preinstalled.

## What it does

- Runs TinyTuya 1.21.2.
- Supports Home Assistant OS `amd64` and `aarch64` systems.
- Uses host networking so TinyTuya can see Tuya devices on the local LAN when performing local discovery/polling.
- Stores TinyTuya output in the app's persistent `/data` directory.
- Exposes the terminal only through Home Assistant Ingress; no direct host port is published.
- Uses manual startup so it does not run continuously on client systems unless intentionally started.

## Tested

The v1.0 release has been tested successfully on Home Assistant OS:

- Python 3.14.5
- TinyTuya 1.20.0
- Tuya Cloud authentication/data retrieval
- Local LAN discovery
- Local LAN polling
- Browser terminal through Home Assistant Ingress

## Recommended companion: Tuya Local

TinyTuya Utility is focused on obtaining the Tuya cloud/device information needed for local control. Once that information is available, the **Tuya Local** Home Assistant integration can be used as the local-control side of the workflow.

Tuya Local maintains device configuration files that map Tuya data points (DPs) to Home Assistant entities. Recent releases include continued protocol 3.4/3.5 support and local device discovery improvements. This utility is not affiliated with or endorsed by the Tuya Local project; the integration is listed here simply because it is a useful companion to the TinyTuya workflow.

[Tuya Local — make-all/tuya-local](https://github.com/make-all/tuya-local)

## Start the wizard

After installing and starting the app, click **Open Web UI**.

At the terminal prompt run:

```bash
python -m tinytuya wizard
```

The wizard will prompt for a Tuya developer project's API key and secret and walk through retrieving cloud and local device information.

The resulting TinyTuya files are stored in `/data` and survive an app restart.

## Client workflow

For remote client setup:

1. Connect to the client's Home Assistant through Tailscale or another supported remote-access method.
2. Add the Prickly Guy HA Tools repository to the Home Assistant App Store.
3. Install **TinyTuya Utility**.
4. Start the app and click **Open Web UI**.
5. Run `python -m tinytuya wizard`.
6. Enter the client's Tuya IoT credentials when prompted.
7. Verify that TinyTuya can retrieve the expected cloud data and discover/poll the Tuya devices on the local LAN.
8. Use the resulting local device information when configuring the intended Home Assistant integration, such as Tuya Local.
9. Stop the app when finished.
10. Remove the app when it is no longer needed.

## Security / cleanup

This app uses host networking because local Tuya discovery and polling require LAN access. Home Assistant therefore treats this app as having broader network access than a normal isolated app.

Treat all TinyTuya credential and device files as sensitive. In particular, do not publish or commit files containing Tuya API secrets or local device keys.

Before removing the app, copy only the required device information to the intended integration. For a client installation, stopping and removing the app after setup is recommended.
