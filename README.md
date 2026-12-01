<p align="center"><img src="screenshots/icon.png" width="128" alt="Breachline icon"></p>

# Breachline

A free tactical first-person shooter for Windows, macOS and Linux. Fight waves of enemies or play Team Deathmatch on
three maps, alone against bots or with friends over the network, with ray-traced lighting on NVIDIA RTX graphics cards
and Apple M4 Macs. Built to run on 4 GB graphics cards.

![Breachline](screenshots/hero.jpg)

## Download

Get the latest version from **[Releases](https://github.com/abshar1976/breachline/releases/latest)**.

| System | File | How to install |
|---|---|---|
| Windows 10/11 | `Breachline-<version>-Windows-x64.zip` | Extract the folder and run `Breachline.exe`. If SmartScreen appears: *More info → Run anyway*. |
| macOS (Apple Silicon) | `Breachline-<version>-macOS-arm64.zip` | Drag `Breachline.app` to Applications. The first time, right-click it → *Open*. |
| Ubuntu / Debian | `Breachline-<version>-Linux-amd64.deb` | `sudo apt install ./Breachline-*.deb` |
| Arch Linux | `breachline-<version>-1-x86_64.pkg.tar.zst` | `sudo pacman -U ./breachline-*.pkg.tar.zst`, or from the AUR: `yay -S breachline` |
| Any Linux (Flatpak, auto-updates) | [breachline.flatpakref](https://abshar1976.github.io/breachline/breachline.flatpakref) | `flatpak install --user https://abshar1976.github.io/breachline/breachline.flatpakref`, or the `.flatpak` file from Releases. Updates arrive through `flatpak update` and software centers. |
| Any Linux | `Breachline-<version>-Linux-x64.tar.gz` | Extract and run `./breachline` |

## Features

- **Three maps:** Depot, a desert compound; Outpost, a walled village; Freight, a container port with gantry cranes.
- **Two modes:** Waves (co-op in multiplayer) and Team Deathmatch, with bots filling empty slots.
- **Bots that think:** four difficulty levels that change how enemies fight: cover, flanking, call-outs, pre-aiming.
- **Multiplayer:** host and join over your local network, or over the internet with TCP port 27960 forwarded.
- **Ray tracing:** sun shadows, bounce light and reflections on NVIDIA RTX GPUs and Apple M4 (16 GB+) Macs.
- **Built for 4 GB GPUs:** a GTX 1650 runs it well; dynamic resolution holds 60 FPS.

## System requirements

|  | Minimum | Recommended | Ray tracing |
|---|---|---|---|
| PC | GTX 1650 4 GB, 8 GB RAM, 64-bit Windows 10 or Linux | RTX 3050 4 GB, 16 GB RAM | NVIDIA RTX 20-series or newer |
| Mac | Apple M1, 8 GB, macOS 12 | Apple M3 or newer, 16 GB | Apple M4 or newer, 16 GB |
| Storage | 1.5 GB | 1.5 GB | 1.5 GB |

## Packaging

- `flatpak/`: the Flatpak manifests, AppStream metadata, desktop entry, icons, `.flatpakref` / `.flatpakrepo` and the
  repository's public signing key. `.github/workflows/flatpak.yml` builds each release into the signed Flatpak repository
  on GitHub Pages (https://abshar1976.github.io/breachline/) and attaches a `.flatpak` that updates from it.
- `aur/breachline/`: the AUR package (`PKGBUILD`, `.SRCINFO`) for the prebuilt Linux release.

## License

Breachline is freeware: free to download and play. The game itself is not open source. See [LICENSE.txt](LICENSE.txt),
which also lists the third-party assets and their licenses.
