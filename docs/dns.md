# Blocking ads and tracking with DNS

No extra device and no app needed, works on old and new TVs, easy to undo.

On the TV, open the network status page, then IP settings, and enter the DNS by hand.
French menus: `Réseau > État du réseau > Paramètres IP`. You can also set it in the router for the whole home.

| AdGuard DNS | Address | Note |
|---|---|---|
| Default | `94.140.14.14` | Ads and trackers |
| Family | `94.140.14.15` | Also blocks adult content and puts YouTube in restricted mode, which can hide videos |

## What we tested

DNS lookups from a PC, December 2026. Both addresses blocked:

- `samsungads.com`
- `config.samsungads.com`
- `ads.samsung.com`
- `samsungacr.com`
- `log-config.samsungacr.com`

Not blocked by the default address: `acr0.samsungcloudsolution.com`. So also turn ACR off in the TV settings.
YouTube and Netflix addresses still resolved.

## Limits

- It does **not** remove ads inside YouTube.
- These were lookups from a PC. We did not measure the TV's own traffic.
