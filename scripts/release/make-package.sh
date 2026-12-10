#!/bin/sh
# Build the private zip for a player (full package or update).
#
# Full:   scripts/release/make-package.sh full   VERSION ROM GUIDE_DIR LAUNCHER_APP OUT_DIR
# Update: scripts/release/make-package.sh update VERSION ROM GUIDE_DIR OUT_DIR
#
# VERSION is a short label such as FB87. ROM must be a RELEASE=1 build.
# LAUNCHER_APP is a built "Play Pokémon Meridian.app" (it holds mGBA.app and the
# icon; see build-launcher.sh). The zip never contains a .sav file.
set -eu
MODE="$1"; VERSION="$2"; ROM="$3"; GUIDE="$4"
HERE="$(cd "$(dirname "$0")" && pwd)"
if [ "$MODE" = full ]; then APP="$5"; OUT="$6"; else OUT="$5"; fi
NAME="Pokémon Meridian"
STAGE="$(mktemp -d)"
trap 'rm -rf "$STAGE"' EXIT
mkdir -p "$OUT"

if [ "$MODE" = full ]; then
  DIR="$STAGE/$NAME"
  mkdir "$DIR"
  ditto --noextattr "$APP" "$DIR/Play $NAME.app"
  xattr -cr "$DIR/Play $NAME.app"
  codesign --verify --strict "$DIR/Play $NAME.app"
  codesign --verify --strict "$DIR/Play $NAME.app/Contents/Resources/mGBA.app"
  sed "s/{VERSION}/$VERSION/" "$HERE/START HERE.txt" > "$DIR/START HERE.txt"
  ZIP="$OUT/$NAME $VERSION.zip"
else
  DIR="$STAGE/$NAME $VERSION update"
  mkdir "$DIR"
  cat > "$DIR/HOW TO UPDATE.txt" <<EOF
POKÉMON MERIDIAN UPDATE ($VERSION)

1. Quit the game (mGBA menu, then Quit mGBA).
2. Drag "$NAME.gba" from here into your Pokémon Meridian folder and
   choose Replace. Do the same with the "Player's Guide" folder.
3. Keep your "$NAME.sav"! Open the game and choose CONTINUE.

If a spot looks odd, walk out of that area and back in.
EOF
  ZIP="$OUT/$NAME $VERSION update.zip"
fi

cp "$ROM" "$DIR/$NAME.gba"
ditto --noextattr "$GUIDE" "$DIR/Player's Guide"
find "$DIR" -name '*.sav' -o -name '.DS_Store' | while read -r f; do rm -f "$f"; done
rm -f "$ZIP"
ditto -c -k --keepParent --norsrc --noextattr "$DIR" "$ZIP"
echo "built: $ZIP"
shasum -a 256 "$ZIP"
