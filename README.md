<div align="center">

<img src="res/images/downloading.png" alt="GUIDownloader logo" width="96">

# GUIDownloader

A simple YouTube downloader with a desktop GUI built with Python, PySide6 and [yt-dlp](https://github.com/yt-dlp/yt-dlp).

[![Latest release](https://img.shields.io/github/v/release/caicesardev/GUIDownloader?label=release&color=2ea44f)](https://github.com/caicesardev/GUIDownloader/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)
![Qt 6](https://img.shields.io/badge/Qt-PySide6-41CD52?logo=qt&logoColor=white)

[**Download for Windows**](https://github.com/caicesardev/GUIDownloader/releases/latest) · [Features](#features) · [Getting started](#getting-started)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="res/images/screenshots/formats-dark.png">
  <img src="res/images/screenshots/formats-light.png" alt="Main window listing the available video formats with resolution, frame rate, codec and size" width="640">
</picture>

</div>

Educational project released under the MIT license. The interface is in Spanish and follows the light or dark theme of the system.

## Preview

<table>
<tr>
<td align="center" valign="top" width="50%">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="res/images/screenshots/audio-dark.png">
  <img src="res/images/screenshots/audio-light.png" alt="Audio tab with bitrate, codec and output format selectors" width="420">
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
Speed, remaining time and one-click cancellation.

</td>
</tr>
<tr>
<td align="center" colspan="2">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="res/images/screenshots/settings-dark.png">
  <img src="res/images/screenshots/settings-light.png" alt="Settings dialog with the download folder and FFmpeg location" width="420">
</picture>

**Settings**<br>
Choose the download folder, a custom FFmpeg and, if you need it, the browser session to use.

</td>
</tr>
</table>

## Features

- Lists every format YouTube offers for a video:
  - **Video**: resolution, frame rate, HDR, container, codec (H.264, VP9, AV1) and size.
  - **Audio**: bitrate, container, codec (AAC, Opus), size and language when there are several tracks.
- Downloads video in MP4, WEBM or MKV (only containers compatible with the selected codec are offered), merging the best matching audio track.
- Downloads audio as MP3, M4A, Opus, FLAC, WAV or the original stream without conversion.
- Progress bar, speed and remaining time, and cancellation (partial files are cleaned up).
- Playlist parameters in the URL are ignored: only the selected video is downloaded.
- FFmpeg is bundled through `imageio-ffmpeg`; a custom FFmpeg folder can be set in *Archivo > Configuración*.
- If YouTube asks to confirm you are not a bot, you can let the app use the YouTube session of your browser in *Archivo > Configuración*. It is off by default: enabling it reads that browser's cookies, and YouTube may restrict the account. Firefox works best on Windows.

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

## Regenerating the UI

After editing the `.ui` files with Qt Designer (`pyside6-designer`):

```bash
cd app
pyside6-uic ui/MainWindow.ui -o ui/MainWindow_ui.py
pyside6-uic ui/Settings.ui -o ui/Settings_ui.py
pyside6-uic ui/About.ui -o ui/About_ui.py
pyside6-rcc images.qrc -o images_rc.py
```

## Project structure

```
app/
├── main.py                 Entry point
├── constants.py
├── src/
│   ├── models/             Formats, metadata and download requests
│   ├── services/           yt-dlp options, format parsing, FFmpeg lookup, URL validation
│   ├── settings/           Persistent user preferences
│   ├── utils/              Size, duration and codec formatting
│   ├── windows/            Main, settings and about windows
│   └── workers/            Background threads for metadata and downloads
├── tests/
└── ui/                     Qt Designer files and generated code
```
