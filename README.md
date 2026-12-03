<p align="center"><img src="screenshots/icon.png" width="128" alt="Strikeline icon"></p>

# Strikeline

A free tactical first-person shooter for Windows, macOS and Linux. Five modes on five maps, by day or at night, alone
against bots or with friends over the network, with ray-traced lighting on NVIDIA RTX graphics cards and Macs with an Apple M4, M5, M6 or newer chip.
Built to run on 4 GB graphics cards.

*Strikeline was called Breachline until version 1.7.1. Settings carry over, and the Linux packages replace the old one.*

![Strikeline](screenshots/hero.jpg)

![Refinery at night](screenshots/refinery-night.jpg)

## Download

Get the latest version from **[Releases](https://github.com/abshar1976/strikeline/releases/latest)**.

| System | File | How to install |
|---|---|---|
| Windows 10/11 | `Strikeline-<version>-Windows-x64.zip` | Extract the folder and run `Strikeline.exe`. If SmartScreen appears: *More info → Run anyway*. |
| macOS (Apple Silicon) | `Strikeline-<version>-macOS-arm64.zip` | Drag `Strikeline.app` to Applications. The first time, right-click it → *Open*. |
| Ubuntu / Debian | `Strikeline-<version>-Linux-amd64.deb` | `sudo apt install ./Strikeline-*.deb` |
| Arch Linux | `strikeline-<version>-1-x86_64.pkg.tar.zst` | `sudo pacman -U ./strikeline-*.pkg.tar.zst` (an AUR package is coming) |
| Any Linux (Flatpak, auto-updates) | [strikeline.flatpakref](https://abshar1976.github.io/strikeline/strikeline.flatpakref) | `flatpak install --user https://abshar1976.github.io/strikeline/strikeline.flatpakref`, or the `.flatpak` file from Releases. Updates arrive through `flatpak update` and software centers. |
| Any Linux | `Strikeline-<version>-Linux-x64.tar.gz` | Extract and run `./strikeline` |

**Updates:** from 1.8.0 the Windows, macOS and Linux `.tar.gz` versions update themselves. The game downloads a new
version in the background, checks it, and installs it when you restart (or right away with *Restart now*). The `.deb`
and Arch packages update with a newer package, and the Flatpak with `flatpak update`. On 1.7.2 or older, download 1.8.0
once by hand.

## Features

- **Five maps, day or night:** Depot, a desert compound; Outpost, a walled village; Freight, a container port; Refinery,
  tank farms and pipe racks under burning flare stacks; Airfield, a runway, hangar, control tower and cargo plane. At
  night the lamps and floodlights come on and your gun has a flashlight (F).
- **Five modes:** Waves (co-op), Team Deathmatch, Hardpoint (hold the moving zone), Free-for-All and Gun Game.
- **Seven weapons:** AK-47, MP5, M14, M1911, MAC-10, M700 and a lever-action rifle. Choose a loadout, pick up any gun a
  fallen enemy drops (E), throw frag grenades (G), and earn a UAV on the radar with three kills in one life.
- **Bots that think:** four difficulty levels that change how enemies fight: cover, flanking, grenades, call-outs,
  pre-aiming. At night they only see you near a lamp, by your muzzle flash or your flashlight.
- **Multiplayer:** every mode, online or on your local network. Host a game and friends join with its 6-character
  game code or pick it from the list of open games: no IP address, no port forwarding. Bots fill empty slots.
- **Ray tracing:** sun shadows, bounce light and reflections on NVIDIA RTX GPUs and on Macs with an Apple M4 or newer
  chip and 16 GB+ (M5, M6 and later included). It scales with the chip: Pro, Max and Ultra chips get full-quality bounce
  light at a higher resolution.
- **Built for 4 GB GPUs:** a GTX 1650 runs it well; dynamic resolution holds 60 FPS.

## System requirements

|  | Minimum | Recommended | Ray tracing |
|---|---|---|---|
| PC | GTX 1650 4 GB, 8 GB RAM, 64-bit Windows 10 or Linux | RTX 3050 4 GB, 16 GB RAM | NVIDIA RTX 20-series or newer |
| Mac | Apple M1, 8 GB, macOS 12 | Apple M3 or newer, 16 GB | Apple M4 / M5 / M6 or newer, 16 GB |
| Storage | 1.5 GB | 1.5 GB | 1.5 GB |

## Packaging

- `flatpak/`: the Flatpak manifests, AppStream metadata, desktop entry, icons, `.flatpakref` / `.flatpakrepo` and the
  repository's public signing key. `.github/workflows/flatpak.yml` builds each release into the signed Flatpak repository
  on GitHub Pages (https://abshar1976.github.io/strikeline/) and attaches a `.flatpak` that updates from it.
- `aur/strikeline/`: the AUR package (`PKGBUILD`, `.SRCINFO`) for the prebuilt Linux release.

## License

Strikeline is freeware: free to download and play. The game itself is not open source. See [LICENSE.txt](LICENSE.txt),
which also lists the third-party assets and their licenses.
