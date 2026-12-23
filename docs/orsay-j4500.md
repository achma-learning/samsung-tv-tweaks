# UE32J4500: 32" LED, 2015

Firmware shown: `1150`. The label says type UE32J4500, model code UE32J4500AW.

## System

Very likely **Orsay**, Samsung's system before Tizen. This is not confirmed by Samsung. The signs:

- Ports 8001, 8002 and 26101 (used by Tizen) are closed. Ports 7676 and 8080 are open.
- A sister model from 2015 (UE48J5248) is listed as Orsay by [samsung-orsay-remote](https://github.com/xick/samsung-orsay-remote).

So TizenTube, Glass Home and Apps2Samsung are not for this TV.

## What is worth doing

- Turn automatic updates off, delete unused apps, set an ad-blocking [DNS](dns.md).
- Keep the stock YouTube app: it still worked in December 2026 (with ads).
- For films, use a USB disk. Jellyfin needs a server that stays on.
- To show a Windows laptop on the TV: `Windows + K` (Screen Mirroring). Picture and sound only, it does not control the TV.

## Controlling it from a PC

| Test | Result |
|---|---|
| Open and close YouTube (DIAL) | Works |
| Read volume, brightness, contrast, sharpness (UPnP) | Works, but reading volume failed while on an HDMI input |
| Send remote keys through UPnP (volume, source) | TV answers OK, nothing happens |
| PIN pairing ([SmartCrypto](https://github.com/eclair4151/SmartCrypto) method) | No PIN ever appeared |
| Change menu settings | No way found, use the remote |

## Projects for Orsay (not tested by us)

| Project | What it does | Catch |
|---|---|---|
| [orsay-revival](https://github.com/bszabi05/orsay-revival) | Guide for 2015 J series, IPTV player | Needs developer login |
| [OrsayTube](https://github.com/akcayemircan/OrsayTube) | YouTube without ads | An Android phone must stay on |
| [samsung-orsay-tv](https://github.com/alanddos/samsung-orsay-tv) | YouTube without ads, IPTV | A PC with Docker must stay on |
| [iSponsorBlockTV](https://github.com/dmunozv04/iSponsorBlockTV) | Mutes and skips ads in the stock app | A computer must stay on, Orsay not listed as supported |
| [Jellyfin-Orsay-Installer](https://github.com/Apps2Samsung/Jellyfin-Orsay-Installer) | Installs Jellyfin | Archived, needs a server |

Orsay developer mode does not use `12345`. Guides sign in to the TV with a special account named `develop`.
On our TV the account menu was greyed out, so we could not try it.
