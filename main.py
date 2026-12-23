import gi

gi.require_version("Gtk", "4.0")

from gi.repository import Gtk, GLib
from terminal import PettyTerminal


class Petty(Gtk.Application):
    def __init__(self):
        super().__init__(
            application_id="io.github.redzd.petty"
        )

    def do_activate(self):
        window = Gtk.ApplicationWindow(
            application=self,
            title="Petty"
        )

        petty_terminal = PettyTerminal()

        window.set_child(petty_terminal.terminal)
        window.set_default_size(800, 500)
        window.present()

        def focus_terminal():
            petty_terminal.terminal.grab_focus()
            return GLib.SOURCE_REMOVE

        GLib.idle_add(focus_terminal)


app = Petty()
app.run()
