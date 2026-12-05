#!/bin/sh
# Rebuild the launcher executable inside an existing "Play Pokémon Meridian.app"
# and re-sign it ad hoc.
# Usage: scripts/release/build-launcher.sh "/path/Play Pokémon Meridian.app"
# The app bundle already holds Info.plist, Resources/AppIcon.icns (make-app-icon.py)
# and Resources/mGBA.app. iCloud Desktop folders add FinderInfo, which breaks
# codesign, so the bundle is signed in a temporary copy and copied back.
set -eu
APP="$1"
HERE="$(cd "$(dirname "$0")" && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
swiftc -O -target arm64-apple-macos13.0 -o "$TMP/PlayMeridian" "$HERE/launcher/main.swift"
ditto --noextattr "$APP" "$TMP/app.app"
xattr -cr "$TMP/app.app"  # ditto keeps FinderInfo on folders
cp "$TMP/PlayMeridian" "$TMP/app.app/Contents/MacOS/PlayMeridian"
codesign --force --sign - "$TMP/app.app/Contents/MacOS/PlayMeridian"
codesign --force --sign - "$TMP/app.app"
codesign --verify --strict "$TMP/app.app"
rm -rf "$APP"
ditto --noextattr "$TMP/app.app" "$APP"
xattr -cr "$APP"
if codesign --verify --strict "$APP"; then
  echo "launcher rebuilt and signed: $APP"
else
  echo "installed; the folder added Finder info again (iCloud). The signature itself verified in the temp copy." >&2
fi
