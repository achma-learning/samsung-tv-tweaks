# TQ55Q68DAUXXC: 55" QLED, 2024, Tizen 8.0

Firmware tested: `T-NKLDDEUC-1400.0`. Update 6500 was offered but not installed, so nothing here is tested on it.

## What worked

- ACR, interest-based ads and automatic updates turned off in the settings.
- Unused apps removed.
- [TizenTube](https://github.com/reisxd/TizenTube) 2.1.1 (YouTube without ads) installed as a standalone app with [Apps2Samsung](https://github.com/Apps2Samsung/Apps2Samsung) 3.3.1.
- [Glass Home](https://github.com/victaphu/glass-home-samsung-tv) (a minimalist home screen, MIT) installed the same way.

## Installing apps from a PC

1. On the TV: Apps, type `12345`, turn Developer Mode on, enter your **PC's** local IP address.
2. Unplug the TV for a minute, then turn it on again. Port 26101 should now be open.
3. In Apps2Samsung, sign in to Samsung to create the certificate. We used the **Partner** level.
4. Install the app. The PC is not needed afterwards.

The certificate is tied to the TVs registered in it, so a new TV must be added.

## Good to know

- The stock YouTube app conflicted with TizenTube here. Uninstalling it first fixed that.
- After standby, TizenTube can show normal YouTube. Hold Back to close it, then open it again.
- In December 2026 the Apps2Samsung catalog also listed a TizenTube "2.4.1". It is a third-party fork with the same app ID, not an official update. Be careful with "Update all".
- To start in your own home app: turn off the Smart Hub home screen at start-up and turn on automatic launch of the last app. The TV reopens the **last app used**, not always the same one.
- TV-Store (an app shop on the TV) is marked experimental by its authors and copies your signing certificates to the TV. We skipped it.

## Not tested

- The Home button: [AeroTizen](https://github.com/helalaou/AeroTizen) can take it over without root. Users report success on some Tizen 8 TVs and failure on others.
