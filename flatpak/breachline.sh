#!/bin/sh
# Electron's setuid sandbox cannot run inside Flatpak; zypak (from the Electron BaseApp) provides it.
exec zypak-wrapper /app/breachline/breachline "$@"
