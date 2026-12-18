#!/bin/sh
set -eu
cd "$(dirname "$0")"
base="${XDG_DATA_HOME:-$HOME/.local/share}"
dest="$base/handy-clock"
mkdir -p "$dest" "$base/applications"
install -m 755 handy "$dest/"
install -m 644 landscape.py "$dest/"
cat > "$base/applications/io.handy.Clock.desktop" <<EOF
[Desktop Entry]
Type=Application
Name=Handy Clock
Comment=World clocks, alarms, timers and focus sessions
Exec="$dest/handy"
Icon=preferences-system-time
Categories=Utility;Clock;
Terminal=false
EOF
install -m 755 widget "$dest/"
cat > "$base/applications/io.handy.Widget.desktop" <<EOF
[Desktop Entry]
Type=Application
Name=Handy Clock Widget
Exec="$dest/widget"
Icon=preferences-system-time
Categories=Utility;Clock;
Terminal=false
EOF
if command -v gnome-shell >/dev/null && gnome-shell --version | grep -q 'Shell 50'; then
    extension="$base/gnome-shell/extensions/handy-clock@deepak.local"
    mkdir -p "$extension"
    install -m 644 extension/metadata.json extension/extension.js "$extension/"
fi
startup="${XDG_CONFIG_HOME:-$HOME/.config}/autostart"
mkdir -p "$startup"
install -m 644 "$base/applications/io.handy.Widget.desktop" "$startup/io.handy.Widget.desktop"
# Keep the login entry independent of the hidden application launcher.
echo 'NoDisplay=true' >> "$base/applications/io.handy.Widget.desktop"
