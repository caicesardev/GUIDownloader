<div align="center">

<img src="res/images/logo.png" alt="GUIDownloader logo" width="128">

# GUIDownloader

A simple YouTube downloader with a desktop GUI built with Python, PySide6 and [yt-dlp](https://github.com/yt-dlp/yt-dlp).

[![Latest release](https://img.shields.io/github/v/release/caicesardev/GUIDownloader?label=release&color=ff8a1f)](https://github.com/caicesardev/GUIDownloader/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)
![Qt 6](https://img.shields.io/badge/Qt-PySide6-41CD52?logo=qt&logoColor=white)

[**Download for Windows**](https://github.com/caicesardev/GUIDownloader/releases/latest) · [Features](#features) · [Getting started](#getting-started)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="res/images/screenshots/formats-dark.png">
  <img src="res/images/screenshots/formats-light.png" alt="Main window with the video thumbnail and the available formats with resolution, frame rate, codec and size" width="640">
</picture>

</div>

Educational project released under the MIT license. Available in English, Spanish, French, German, Italian and Brazilian Portuguese, with light and dark themes.

## Preview

<table>
<tr>
<td align="center" valign="top" width="50%">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="res/images/screenshots/audio-dark.png">
  <img src="res/images/screenshots/audio-light.png" alt="Audio tab with the quality and format selectors and a finished download" width="420">
</picture>

**Audio extraction**<br>
Pick a track and save it as MP3, M4A, Opus, FLAC, WAV or the original stream.

</td>
<td align="center" valign="top" width="50%">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="res/images/screenshots/downloading-dark.png">
  <img src="res/images/screenshots/downloading-light.png" alt="Download in progress with percentage, speed and remaining time" width="420">
</picture>

**Live progress**<br>
The cat reaches the yarn when the download is done. Speed, remaining time and one-click cancellation.

</td>
</tr>
<tr>
<td align="center" colspan="2">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="res/images/screenshots/settings-dark.png">
  <img src="res/images/screenshots/settings-light.png" alt="Settings dialog with language, theme, download folder, FFmpeg and browser session" width="420">
</picture>

**Settings**<br>
Language, theme, download folder, custom FFmpeg and, if you need it, the browser session to use.

</td>
</tr>
</table>

<sub>Screenshots show sample data. *Big Buck Bunny* © Blender Foundation, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/).</sub>

## Features

- Paste, type or drag a link: the video and its formats appear automatically.
- Lists every format YouTube offers for a video:
  - **Video**: resolution, frame rate, HDR, container, codec (H.264, VP9, AV1) and size.
  - **Audio**: bitrate, container, codec (AAC, Opus), size and language when there are several tracks.
- Downloads video in MP4, WEBM or MKV (only containers compatible with the selected codec are offered), merging the best matching audio track.
- Downloads audio as MP3, M4A, Opus, FLAC, WAV or the original stream without conversion.
- A cat that stretches as the download advances, with speed and remaining time, and cancellation (partial files are cleaned up).
- Six languages and light or dark theme. Both follow the system by default and can be changed in *Settings* without restarting.
- Playlist parameters in the URL are ignored: only the selected video is downloaded.
- FFmpeg is bundled through `imageio-ffmpeg`; a custom FFmpeg folder can be set in *Settings*.
- If YouTube asks to confirm you are not a bot, you can let the app use the YouTube session of your browser in *Settings*. It is off by default: enabling it reads that browser's cookies, and YouTube may restrict the account. Firefox is the most reliable. Chrome and Edge cannot be used on Windows because they [protect their cookies](https://github.com/yt-dlp/yt-dlp/issues/10927), so they are not listed there.

## Requirements

- Python 3.10 or newer.
- Dependencies in `requirements.txt` (`yt-dlp` includes `deno`, which YouTube requires to unlock every format).

## Getting started

```bash
python -m venv env
env\Scripts\activate
pip install -r requirements.txt
cd app
python main.py
```

## Tests

```bash
cd app
python -m unittest discover -s tests
```

## Building the Windows executable

Prebuilt binaries are attached to every [release](https://github.com/caicesardev/GUIDownloader/releases).
To build one yourself, from an activated virtual environment:

```bash
pip install -r requirements-dev.txt
powershell -ExecutionPolicy Bypass -File build.ps1
```

The script produces `dist/GUIDownloader/GUIDownloader.exe` (with FFmpeg and deno bundled) and a zip ready to publish.

## Editing the UI and the translations

The source texts are written in English. After editing the `.ui` files with Qt Designer (`pyside6-designer`),
any text in the code or a translation in `app/translations/*.ts` (`pyside6-linguist`), run from an activated virtual environment:

```bash
powershell -ExecutionPolicy Bypass -File generate.ps1
```

The script regenerates the UI code, adds new texts to the `.ts` files and embeds the compiled translations.
To add a language, include it in `generate.ps1`, `app/translations.qrc` and `app/src/models/language.py`.

## Project structure

```
app/
├── main.py                 Entry point
├── constants.py
├── src/
│   ├── models/             Formats, metadata, download requests, failures, languages and themes
│   ├── services/           yt-dlp options, format and failure parsing, FFmpeg lookup, appearance
│   ├── settings/           Persistent user preferences
│   ├── utils/              Size, duration and codec formatting
│   ├── widgets/            Cat progress bar, peeking cat, outlined titles and hard shadows
│   ├── windows/            Main window, video panel, settings, about and stylesheet
│   └── workers/            Background threads for metadata and downloads
├── tests/
├── translations/           Qt translation files
└── ui/                     Qt Designer files and generated code
res/
├── fonts/                  Bundled fonts and their license
└── images/                 Logo, cats, icons and screenshots
```

## Credits

The app bundles [Bagel Fat One](https://github.com/JAMO-TYPEFACE/BagelFat) and [Atkinson Hyperlegible Next](https://github.com/googlefonts/atkinson-hyperlegible-next), both under the [SIL Open Font License 1.1](res/fonts/OFL.txt).
