# Changelog

## 1.1.0

- Guided local-first menu, saved devices and keys, help, confirmed cleanup, advanced terminal and build information.
- Documented Tuya Local cloud-assisted setup and developer credential requirements.
- Retained branch's TinyTuya 1.21.2 pin.
- DEV.1: LAN discovery, menu, wizard launch, cleanup and Ingress tested on amd64 HA OS.
- DEV.2: Fix snapshot protocol field, blank device names, build formatting and discovery guidance.
- DEV.2 regression tests passed on AMD64. Production cloud local-key retrieval passed for all but two unidentified devices. ARM64 runtime testing remains outstanding.
- Release build identity reports runtime version, build timestamp and source checksums; unavailable Git metadata is explicitly identified.

## 1.0.1

- Disable Docker init for S6 compatibility.
- Successfully tested cloud and LAN polling on HA OS.

## 1.0.0

- Initial TinyTuya 1.20.0 app with Ingress and persistent storage.
