<p align="center"><img src="docs/logo/png/logo-horitzontal-1600.png" width="640" alt="Quina Barra!"></p>

# Quina Barra!

[Català](README.md) · **English**

*Your town's weather on the Windows taskbar, in Catalan (and ten other languages).*

A widget for Windows 11 that puts **your town's weather** on the left of the taskbar, where Windows' own weather widget used to be (yes, the one that sometimes talks to you in Arabic), but **in your language** and with no news and no ads.

![The widget on the taskbar](docs/captures/barra.png)

**[⬇ Download the latest version](https://github.com/PepPepet/quina-barra/releases/latest)** · a single file, `QuinaBarra.exe`, no installer.

<p>
  <img src="docs/captures/panell-fosc.png" width="380" alt="Panel in dark mode">
  <img src="docs/captures/panell-clar.png" width="380" alt="Panel in light mode">
</p>

The screenshots show the widget in Catalan, the language it was made in.

## What it does

- **Current weather on the taskbar**: icon, temperature and sky conditions, always in view.
- **You choose the places** (towns, cities or neighbourhoods) and you can save several. It never uses your IP address, which often places you somewhere else.
- **More reliable temperature**: the average of three models (Météo-France, ICON and ECMWF).
- **What's coming**: a one-sentence summary of the rain over the next few hours and of where temperatures are heading.
- **Next 24 hours** and **next 10 days**.
- **Tiles** for precipitation, wind, sunrise and sunset, UV index, air quality (official ICA scale), visibility, humidity and pressure. Each tile opens a **detail page** with an hourly chart and an explanation.
- **Sea**, for coastal places: waves, period, swell, water temperature and the state of the beaches (flag, jellyfish, water clarity).
- **Rain radar** for the last 2 hours, animated, on an OpenStreetMap map.
- **Settings** (gear icon in the ⋯ menu): the language and **Customize the panel**, to choose which blocks you want to see and in what order. Whatever you hide is no longer downloaded.
- For municipalities in Catalonia, a direct link to the **Meteocat** forecast.
- **In eleven languages**: Catalan, Valencian, Galician, Basque, Asturian, Aragonese, Occitan, Aranese, Algherese, English and Luxembourgish (only just started: whatever is missing shows up in English). It follows your Windows language if it has it (otherwise a new installation shows up in English; if you already had it before, in Catalan), and you can change it in **Settings**. Ready for right-to-left languages such as Arabic or Hebrew.
- Light mode, dark mode or the same as Windows. It hides while you watch a full-screen video.
- Lightweight: about 100 MB of memory and practically no CPU.

<p>
  <img src="docs/captures/detall-vent.png" width="250" alt="Wind detail">
  <img src="docs/captures/detall-sol.png" width="250" alt="Sunrise and sunset">
  <img src="docs/captures/personalitza.png" width="250" alt="Settings: language and panel blocks">
</p>

## How to install it

1. Download `QuinaBarra.exe` from the [latest version page](https://github.com/PepPepet/quina-barra/releases/latest) and save it wherever you like (for example, in `C:\Users\<your user>\QuinaBarra`).
2. Double-click it. Since the program has no paid digital signature, Windows may show **"Windows protected your PC"**: click **More info** → **Run anyway**.
3. The first time, it will ask for your place.
4. To make it start on its own: **⋯** menu → **About** → tick **Start with Windows**.

Once a day it checks whether there is a new version. It doesn't download or install it by itself: it lets you know and opens the GitHub page of the new version.

## How to use it

- **Click** the widget: opens the panel. **Click** a tile: opens its detail. To go back: the ← arrow, the Esc key or the mouse's side "back" button.
- **Place pills**: one click jumps to it; **drag them** to change their order (the first one is the main one); **+ Add** saves a new one; with the **right button** you can make it the main place, rename it, move it or remove it. The main place (★) is the one shown on the taskbar.
- **Arrange the panel** (at the very bottom): drag the cards to change their order and click **Done**.
- **⋯ menu**: Settings (language and panel blocks), About and Close the widget.

## Languages

| Language | File |
|---|---|
| Catalan (the language it was made in) | `src/textos/ca.json` |
| English (the source for translations) | `src/textos/en.json` |
| Valencian | `src/textos/ca-valencia.json` |
| Galician | `src/textos/gl.json` |
| Basque | `src/textos/eu.json` |
| Asturian | `src/textos/ast.json` |
| Aragonese | `src/textos/an.json` |
| Occitan | `src/textos/oc.json` |
| Aranese | `src/textos/oc-aranes.json` |
| Algherese | `src/textos/ca-alguer.json` |
| Luxembourgish (started) | `src/textos/lb.json` |

<p>
  <img src="docs/captures/panell-gl.png" width="380" alt="Panel in Galician">
  <img src="docs/captures/panell-eu.png" width="380" alt="Panel in Basque">
</p>

We are from Catalonia and we made the widget in Catalan. Luxembourgish comes from the [translatewiki.net](https://translatewiki.net/wiki/Translating:Quina_Barra!) community. We translated the other languages with the help of Claude, Anthropic's AI, and reviewed them carefully, but we are not linguists: if you find mistakes, suggestions are welcome. The widget picks your Windows language if it has it (Windows has Catalan, Valencian, Galician and Basque) and, if not, it shows up in English (or in Catalan, if you already had it before 1.2); you can pick it by hand in **Settings**.

For anyone who wants to translate it:

- **The easiest way is on [translatewiki.net](https://translatewiki.net/wiki/Translating:Quina_Barra!)**, from your browser: translations arrive here by themselves once a language is at least 25% done. Valencian, Aranese and Algherese are not there: for those, open an [issue](https://github.com/PepPepet/quina-barra/issues).
- Each language is a text file in the jquery.i18n format (the one translatewiki.net uses), with MediaWiki language codes. **The source to translate is English** (`en.json`), and `src/textos/qqq.json` explains where each message appears and what each `$1` is.
- A new language = add its file and compile: it shows up in the selector by itself. If a message is missing, the one from the parent language is used (Valencian and Algherese → Catalan; Aranese → Occitan) or, as a last resort, English.
- `{{PLURAL:$1|...}}` accepts all the plural forms of the language, in MediaWiki order (CLDR rules in `src/plurals/`), as well as explicit forms such as `0=...`.
- Right-to-left languages work: windows are mirrored, while charts, the compass, the map and the icons stay the way they should.

## Where it keeps things and how to uninstall it

The settings are in `%APPDATA%\QuinaBarra\` (`config.json`, with the places, the mode and the language; a backup copy `config.bak` and a small log, `registre.log`).

To uninstall it: untick **Start with Windows**, choose **Close the widget** and delete `QuinaBarra.exe` and the `%APPDATA%\QuinaBarra` folder.

## Security

`QuinaBarra.exe` has no paid digital signature, which is why Windows warns you the first time you open it. To check that it's the genuine one:

- The **SHA-256 fingerprint** of each version is in the notes of its [release](https://github.com/PepPepet/quina-barra/releases).
- **Scan of 1.2 on [VirusTotal](https://www.virustotal.com/gui/file/670fd10ba157f63b1fd2ffa2ca1f95b4159ffbd1091e43871c368ee34c2ded10)**: **0 out of 69** antivirus engines flag it (rescan of 2 December 2026). At first, 3 flagged it through automatic detection (CrowdStrike Falcon, SecureAge and Trapmine), a common false positive with small, new programs without a paid signature: we reported it and they fixed it. It may happen again for a few days with new versions.
- **Scan it with the Windows antivirus**: right-click `QuinaBarra.exe` → *Show more options* → **Scan with Microsoft Defender**. Or in PowerShell, from the folder where you keep it: `& "$env:ProgramFiles\Windows Defender\MpCmdRun.exe" -Scan -ScanType 3 -File "$PWD\QuinaBarra.exe"` (it should say *found no threats*).
- The **code is open**: you can read it and compile it yourself (see below).

## Privacy

It doesn't collect any of your data. It only sends the coordinates of the places you have saved to the weather services to ask for their forecast. The settings stay on your computer.

## Where the data comes from

- Forecast, air quality and sea: [Open-Meteo](https://open-meteo.com/) (CC BY 4.0), with models from Météo-France, DWD (ICON), ECMWF and Copernicus (CAMS). The place search uses the Open-Meteo geocoder (based on GeoNames).
- Air quality classified with the official **ICA** scale of the Spanish [MITECO](https://www.miteco.gob.es/ca/calidad-y-evaluacion-ambiental/temas/atmosfera-y-calidad-del-aire/visualizacion-datos-calidad-del-aire/ica.html): particles as a 24-hour average, ozone over 8 hours, NO₂ and SO₂ from the last hour.
- Official names and codes of the municipalities of Catalonia: [Idescat](https://www.idescat.cat/).
- State of the beaches: [Government of Catalonia open data](https://analisi.transparenciacatalunya.cat/d/4baz-cjv2) (only during the bathing season; outside it, the last state is shown with its date).
- Radar: [RainViewer](https://www.rainviewer.com/).
- Map: © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright). Tiles are kept on disk for 30 days so as not to overload their servers.

## Compile it yourself

The source code is in `src\` (C#, .NET Framework 4.8, which Windows already includes). You don't need to install anything:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File src\build.ps1
```

The `.exe` ends up in `exe\QuinaBarra.exe`. With `QuinaBarra.exe /prova <folder> [language]` it takes screenshots of every screen without touching your settings (for example, `/prova C:\captures gl` takes them in Galician) and warns you if a message is missing or if some show up in English because they aren't translated.

The tests for plurals, fallback languages and language codes:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File src\proves\prova-plurals.ps1
```

Suggestions and bugs go to the [issues](https://github.com/PepPepet/quina-barra/issues), in Catalan or English.

## Authorship and licence

Made by [Pep Payo](https://peppayo.com) with the help of Claude, Anthropic's AI.

Open source under the **MIT licence** (see the [LICENSE](LICENSE) file): you can use, copy, modify and share it freely, as long as you keep the copyright notice. It is provided as is, without any warranty.

The plural rules in `src/plurals/` are the [CLDR](https://cldr.unicode.org/) data (© Unicode, Inc., Unicode-3.0 licence) in the version shipped with [MediaWiki](https://www.mediawiki.org/), with its exceptions.
