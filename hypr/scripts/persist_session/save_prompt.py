#!/usr/bin/env python3
# save_prompt.py
# Light monochrome session save popup for Hyprland

import gi
import os
import subprocess
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk, GLib, Gdk

# Timeout in seconds before auto-close
TIMEOUT = 15

def on_yes(button, window):
    subprocess.run([os.path.expanduser("~/.config/hypr/scripts/persist_session/save_session.sh")])
    notify("Hyprland Session", "Session saved successfully!")
    Gtk.main_quit()

def on_no(button, window):
    notify("Hyprland Session", "Session not saved.")
    Gtk.main_quit()

def notify(title, message):
    try:
        subprocess.run(["notify-send", title, message])
    except Exception:
        pass

# Create main window
window = Gtk.Window()
window.set_default_size(300, 100)
window.set_position(Gtk.WindowPosition.CENTER)
window.set_resizable(False)
window.set_decorated(False)  # remove title bar

# CSS styling
css = b"""
window {
    background-color: #FFFFFF;  /* white background */
}
label {
    color: #000000;  /* black text */
    font-weight: bold;
    font-size: 14px;
}
button {
    background-color: #DDDDDD;  /* light gray button */
    color: #000000;  /* black text */
    border-radius: 4px;
    padding: 6px 12px;
}
button:hover {
    background-color: #BBBBBB;  /* slightly darker on hover */
}
"""
style_provider = Gtk.CssProvider()
style_provider.load_from_data(css)
Gtk.StyleContext.add_provider_for_screen(
    Gdk.Screen.get_default(), style_provider, Gtk.STYLE_PROVIDER_PRIORITY_USER
)

# Vertical box container
vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
vbox.set_border_width(15)

# Label
label = Gtk.Label()
label.set_text("Save your current session?")
label.set_justify(Gtk.Justification.CENTER)
vbox.pack_start(label, True, True, 0)

# Buttons
button_box = Gtk.Box(spacing=10)
yes_button = Gtk.Button(label="Yes")
yes_button.connect("clicked", on_yes, window)
no_button = Gtk.Button(label="No")
no_button.connect("clicked", on_no, window)
button_box.pack_start(yes_button, True, True, 0)
button_box.pack_start(no_button, True, True, 0)

vbox.pack_start(button_box, True, True, 0)
window.add(vbox)
window.show_all()

# Auto-close after TIMEOUT seconds
GLib.timeout_add_seconds(TIMEOUT, lambda: on_no(None, window))

Gtk.main()
