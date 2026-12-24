# arch-repo-music

Music plugins for Arch Linux (x86_64) that the official repositories don't have, built with GitHub Actions and
published as a pacman repository in GitHub Releases (`repo-x86_64`). The recipes are in `packages/`.

| Package | What it is | Formats | Built from |
|---|---|---|---|
| [camshaft](https://github.com/odoare/Camshaft) | Wavetable synth that plays slices of any audio file, up to four modulating each other | VST3, CLAP, app | upstream's release |
| [coolsynth](https://github.com/tomcoolpxl/CoolSynth) | Two layers of analog, FM, wavetable, granular, physical modelling and samples | VST3, CLAP, app | upstream's release |
| [crushclone](https://github.com/doxiedevops/CrushClone) | CamelCrusher recreation: drive, filter, compressor | VST3 | source |
| [dune-crusher](https://github.com/thebabush/dune-crusher) | Distortion, resonant filter and compressor in the style of CamelCrusher, in Rust | CLAP | upstream's release |
| [dussek](https://github.com/ccoors/dussek) | Physically modeled pianos, harpsichords, harps and percussion, and the brass of Weidinger | VST3, CLAP, LV2, apps | upstream's release |
| [filtr](https://github.com/tiagolr/filtr) | FILT-R, a filter modulated by drawn envelopes | VST3, LV2 | upstream's release |
| [gate12](https://github.com/tiagolr/gate12) | GATE-12, a trance gate and volume shaper | VST3, LV2 | upstream's release |
| [jishyn](https://github.com/jakehukkanen/JISHYN) | Wavetable and FM synth in Rust, and its suite of effects | VST3, CLAP | upstream's release |
| [reevr](https://github.com/tiagolr/reevr) | REEV-R, a convolution reverb with modulation before and after it | VST3, LV2 | source |
| [satcomp](https://github.com/thomchantra/SatComp) | Eight saturating effects in Rust: compressors, limiter, EQ, filter, gate, reverb, phase diffusor | VST3, CLAP, command line | upstream's release |
| [time12](https://github.com/tiagolr/time12) | TIME-12, a delay modulated by drawn envelopes | VST3, LV2 | upstream's release |
| [vitalium-git](https://github.com/DISTRHO/DISTRHO-Ports) | Vital's open source; newer than the one in extra's `distrho-ports`, which it conflicts with | VST3, LV2 | source |
| [vitottx](https://github.com/Sakhnovkrg/vitOTTx) | OTT, Vital's multiband compressor | VST3, LV2 | upstream's release |
| [whiskerwave](https://github.com/SpeakingColors/Whiskerwave-vst) | Wavetable synth with six oscillators and an effects rack, a test build | VST3 | upstream's release |
| [zl-equalizer](https://github.com/ZL-Audio/ZLEqualizer) | ZL Equalizer 2, a parametric and dynamic equalizer | VST3, LV2, app | upstream's release |

Several of these are young projects written largely by AI. Keep a limiter on the track, and render what you want to
keep: presets may not survive an update.

CrushClone has no Linux build upstream. This one has the scripts of its window built in, which otherwise come from
the internet every time it opens.

REEV-R is built with a fix for a crash when its window is closed (`packages/reevr/closed-window.patch`).

## Using the repository

Add to `/etc/pacman.conf`:

```ini
[nikarh-music]
Server = https://github.com/nikarh/arch-repo-music/releases/download/repo-$arch
```

Packages and the database are signed. Trust the key:

```bash
curl -fsSL https://raw.githubusercontent.com/nikarh/arch-repo-music/main/repo-signing.pub.asc | sudo pacman-key --add -
sudo pacman-key --lsign-key A567F41CD29540A0
```

## Workflows

Built and published with [gh-pacman-repo](https://github.com/nikarh/gh-pacman-repo); its README describes
`packages.toml` and how a build is decided.

- `Build and Publish Pacman Repo`: nightly, or by hand for chosen packages (`rebuild`, `replace`, `publish`,
  `max_jobs`).
- `Update Packages`: weekly, moves the packages `tools/update-packages` knows to upstream's newest release.
- `Check Plugins`: by hand, installs the published packages, loads every plugin in pluginval or clap-validator and
  takes a screenshot of its window.
- `Remove Packages From Repo Releases`: takes packages out of the releases.
- `CI`: validates `packages.toml` and the recipes.

## License

GPL-3.0, see [LICENSE](./LICENSE), for the recipes. Every plugin has its own.
