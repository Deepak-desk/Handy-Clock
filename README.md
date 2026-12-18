# Handy Clock

A Linux desktop clock with a resizable widget. Plan a meeting across time zones, start a focus session, or pause a countdown without leaving the desktop. Built with Python and GTK 4. Runs locally without an account.

[Install on Linux](#install-on-linux) · [Desktop widget](#desktop-widget) · [Troubleshooting](#troubleshooting)

![Handy Clock showing local time above world clocks for New York, London and Tokyo](preview.png)

## Features

| Tool | What you can do |
| --- | --- |
| World clock | Add cities, switch between 12- and 24-hour time, and preview meeting times in 30-minute steps. |
| Alarms | Schedule a one-time alarm or choose recurring weekdays. Snooze for five minutes. |
| Timers | Run multiple named countdowns, add a minute, and control the next countdown from the widget. |
| Stopwatch | Record laps and splits. Start on the desktop and continue in the main window. |
| Focus | Choose work duration, break duration and number of rounds. Breaks start automatically between rounds. |

## Install on Linux

Use Python 3.9+ with GTK 4.10+ and PyGObject. The installer was tested on Ubuntu 26.04 LTS. The following commands use Ubuntu or Debian package names.

### 1. Install dependencies

```sh
sudo apt update
sudo apt install git python3-gi python3-gi-cairo gir1.2-gtk-4.0 \
  tzdata pulseaudio-utils sound-theme-freedesktop fonts-lato
```

### 2. Download and try it

```sh
git clone https://github.com/Deepak-desk/Handy-Clock.git
cd Handy-Clock
./handy
```

Select **Widget** in the top bar to try the desktop controls. You can also launch the widget directly with `./widget`.

### 3. Add it to your desktop

```sh
./install.sh
```

Run the installer as your regular user. It adds **Handy Clock** to your applications menu and starts the widget at login. It also installs an optional desktop extension on GNOME 50. To disable automatic startup, remove `io.handy.Widget.desktop` from `~/.config/autostart/`. Running the installer again restores this entry.

## Desktop widget

| Focus session | Custom font, color and opacity |
| :---: | :---: |
| ![Widget with pause, reset and stop controls](widget.png) | ![Larger widget with gold serif digits and seconds](widget-custom.png) |

- **Move and resize** by dragging the background or the lower-right triangle.
- **Customize** with the palette button. Choose a landscape, solid color, translucent Glass or local photo. Open **Clock & opacity…** to adjust the typeface, text color, seconds and background opacity.
- **Start a countdown** from **Timer**. Choose 5, 10, 15 or 25 minutes, or open **Custom…** for another duration.
- **Control the displayed timer** with **Pause**, **Resume**, **Reset** or **Stop**. Reset restores the starting duration and pauses it. Stop cancels it. During a focus session, Reset affects the current phase and Stop ends the session.
- **Track elapsed time** with **Stopwatch**. Open the three-dot menu for reset, laps, alarms and focus sessions.

The widget shows the running timer that ends first. When none are running, it shows a paused timer or the next alarm.

### GNOME desktop integration

On GNOME 50, sign out and back in after installation. Enable **Handy Clock Desktop** in the Extensions app. Drag the widget once to save its position. The extension keeps it below other windows across workspaces.

The widget uses X11 or XWayland when available to request exclusion from the dock and window switcher. On a Wayland-only system, your compositor may show it as a regular window. The main clock uses the session's default display backend.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| An alarm rang late | Keep the computer awake and logged in. Handy Clock cannot wake a sleeping computer. Closing the main window keeps active alarms and timers running. |
| No alarm sound | Check system volume and try `paplay /usr/share/sounds/freedesktop/stereo/alarm-clock-elapsed.oga`. |
| A city is missing | Search for a nearby city in the same IANA time zone. |
| A photo disappeared | Keep the original file at the selected path or choose it again. |

## Updates and removal

To update, run `git pull --ff-only` followed by `./install.sh` in the project directory. Restart Handy Clock and the widget to load the new version.

To uninstall, close the widget, disable active alarms and timers, and quit the clock. Disable **Handy Clock Desktop** if enabled. Remove the following installed items. Paths shown use the default XDG directories.

- `~/.local/share/handy-clock/`
- `~/.local/share/applications/io.handy.Clock.desktop` and `io.handy.Widget.desktop` in the same directory
- `~/.config/autostart/io.handy.Widget.desktop`
- `~/.local/share/gnome-shell/extensions/handy-clock@deepak.local/` if installed

Your settings, timer state, alarms and widget preferences remain in `~/.config/handy-clock/`. Keep this directory to reuse them after reinstalling.

## Development

```sh
sudo apt install xvfb xauth x11-utils dbus-daemon python3-pil
./test.sh
```

The tests use temporary settings and virtual displays. They exercise clock views, timer actions, focus transitions and widget customization. They also regenerate the three screenshots in the project root.

Found a bug? [Open an issue](https://github.com/Deepak-desk/Handy-Clock/issues) with your Linux distribution, desktop environment, display session and steps to reproduce it.

## License

Handy Clock is available under the [MIT License](LICENSE).
