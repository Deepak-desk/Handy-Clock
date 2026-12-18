#!/bin/sh
export GDK_BACKEND=x11 GSK_RENDERER=cairo GTK_A11Y=none DBUS_SESSION_BUS_ADDRESS=unix:path=/nonexistent
xvfb-run -a /usr/bin/python3 check_widget.py || exit 1
xvfb-run -a /usr/bin/python3 check_style.py || exit 1
xvfb-run -a dbus-run-session -- /usr/bin/python3 check_actions.py || exit 1
exec xvfb-run -a /usr/bin/python3 check.py
