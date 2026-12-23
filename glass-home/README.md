# Glass Home, simplified

A quiet home screen for Tizen Samsung TVs: clock, calendar, weather, nature photos and a few buttons. No ads and no account.
Based on [Glass Home](https://github.com/victaphu/glass-home-samsung-tv) by its contributors (MIT). The menus are in French.

| Home | Documentaries |
|---|---|
| ![Home screen](screenshots/home.jpg) | ![Documentaries](screenshots/documentaries.jpg) |
| **Settings** | **Screensaver** |
| ![Settings](screenshots/settings.jpg) | ![Screensaver](screenshots/screensaver.jpg) |

The screenshots come from Chrome on a PC, with example settings. They are not photos of a TV.

## What we changed

- Added a monthly calendar and larger weather text, readable from the sofa.
- Added a page with the latest video of the YouTube channels you choose. OK opens TizenTube, not the video itself.
- Added 14 public-domain photos: fire, ocean and space.
- Removed the upstream photo upload service, so the app runs no web server on the TV.
- Back leaves the app and shows Samsung's own screen.

It contacts Open-Meteo for the weather. YouTube is contacted only when you open the documentaries page.

## Install

`GlassHome.wgt` is ready to use with example settings: Paris weather and NASA channels.

1. Follow [Installing apps from a PC](../docs/tizen-q68d.md#installing-apps-from-a-pc).
2. In Apps2Samsung choose **Custom WGT / TPK** and select `GlassHome.wgt`.

It uses the same app ID as the original Glass Home, so you can only have one of them. The TizenTube button needs TizenTube installed.

## Make it yours

1. Edit `settings.json`: city, coordinates, time zone, channels. For a channel whose ID starts with `UC`, `list` is the ID with `UC` replaced by `UULF`, and `video` is the ID of any of its videos.
2. Build it (needs git, Python 3.8+ and an internet connection the first time):

```
pip install pillow
python build.py output
```

The city you choose is stored inside the `.wgt`. Don't share your own build if you want to keep it private.

## Status

This public build was tested in Chrome only. A personal build made from the same code is installed on a TQ55Q68DAUXXC (Tizen 8.0).

## Licences

- Upstream app and the changed files in `src/`: MIT, see [licences/glass-home-MIT.txt](licences/glass-home-MIT.txt). Upstream credits: [licences/glass-home-CREDITS.md](licences/glass-home-CREDITS.md).
- Inter font: SIL Open Font License, see [font/OFL.txt](font/OFL.txt).
- Added photos: listed as CC0 by their sources, see [photos/sources.json](photos/sources.json).
- Weather data: [Open-Meteo](https://open-meteo.com/), CC BY 4.0.
- Video thumbnails in the screenshot: NASA. No endorsement implied.
