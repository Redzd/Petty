import gi

gi.require_version("Gtk", "4.0")

from gi.repository import Gtk, GLib
from terminal import ChattyTerminal


class Chatty(Gtk.Application):
    def __init__(self):
        super().__init__(
            application_id="io.github.redzd.chatty"
        )

    def do_activate(self):
        window = Gtk.ApplicationWindow(
            application=self,
            title="Chatty"
        )

        chatty_terminal = ChattyTerminal()

        window.set_child(chatty_terminal.terminal)
        window.set_default_size(800, 500)
        window.present()

        GLib.idle_add(chatty_terminal.terminal.grab_focus)


app = Chatty()
app.run()
