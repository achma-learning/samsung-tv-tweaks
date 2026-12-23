# samsung-tv-tweaks

Notes on turning Samsung TVs into simple tools: fewer ads, less tracking, fewer apps.
Everything here comes from hands-on tests on two TVs (December 2026), plus public sources where stated.

![Our simplified home screen](glass-home/screenshots/home.jpg)

- **[glass-home/](glass-home/)**: the home screen app above, with its source and screenshots (Tizen only)
- **[docs/workflow.md](docs/workflow.md)**: how we did it, step by step

## First: which system does your TV have?

This decides everything. Guides for Android TV (ADB) or LG (webOS) do **not** work on Samsung.

| System | Years (roughly) | How to recognise it on your network | What you can do |
|---|---|---|---|
| **Tizen** | 2015 and newer | Answers at `http://TV-IP:8001/api/v2/` | Settings, DNS, extra apps such as TizenTube |
| **Orsay** | up to 2015 | Port 8001 closed, answers UPnP discovery (port 7676 on our TV) | Settings, DNS, deleting apps. Little else |

2015 models can be either one, so check before following a guide.

## TVs tested

| Model | Size, year | System | Page |
|---|---|---|---|
| TQ55Q68DAUXXC | 55" QLED, 2024 | Tizen 8.0 | [docs/tizen-q68d.md](docs/tizen-q68d.md) |
| UE32J4500 (UE32J4500AW) | 32" LED, 2015 | Very likely Orsay | [docs/orsay-j4500.md](docs/orsay-j4500.md) |

**Not everything here is certain.** Open questions are listed in [docs/to-confirm.md](docs/to-confirm.md).

## Works on any Samsung TV

1. Turn off ACR (viewing information services) and interest-based ads, if your TV has these settings.
2. Limit voice, camera and microphone access, if present.
3. Delete the apps you don't use.
4. Turn off automatic updates if you install your own apps: an update can break them. The downside is no automatic security fixes.
5. Use an ad-blocking DNS: [docs/dns.md](docs/dns.md).

Avoid **Reset Smart Hub**: it removes accounts and apps, and an old TV may not get its apps back.

## Privacy

If you share your own findings, leave out: serial number, DUID, MAC address, IP addresses, Wi-Fi name, account emails and certificates. The model number and firmware version are enough.

## Contributing and licence

Corrections and results from other models are welcome: open an issue or a pull request.

Free to do what you want with these notes, but there are no guarantees ([Unlicense](LICENSE)).
The `glass-home/` folder includes other people's work under its own licences: see [its README](glass-home/README.md#licences).
The projects linked here also have their own licences.

## Disclaimer

Not affiliated with Samsung. Use at your own risk. Settings and apps change with firmware versions.
