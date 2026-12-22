
import os
import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Vte", "3.91")

from gi.repository import Gtk, Vte, GLib, Gdk


class ChattyTerminal:
    def __init__(self):
        self.terminal = Vte.Terminal()

        self.setup_context_menu()
        self.setup_keyboard_shortcuts()
        self.launch_shell()

    def setup_context_menu(self):
        popover = Gtk.Popover()
        popover.set_parent(self.terminal)

        menu_box = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=4
        )

        popover.set_child(menu_box)

        copy_button = Gtk.Button(label="Copy")
        copy_button.connect(
            "clicked",
            lambda button: (
                self.terminal.copy_clipboard_format(Vte.Format.TEXT),
                popover.popdown()
            )
        )

        menu_box.append(copy_button)
        copy_button.set_sensitive(False)

        self.terminal.connect(
            "selection-changed",
            lambda term: copy_button.set_sensitive(
                term.get_has_selection()
            )
        )

        paste_button = Gtk.Button(label="Paste")
        paste_button.connect(
            "clicked",
            lambda button: (
                self.terminal.paste_clipboard(),
                popover.popdown()
            )
        )

        menu_box.append(paste_button)

        select_all_button = Gtk.Button(label="Select All")
        select_all_button.connect(
            "clicked",
            lambda button: (
                self.terminal.select_all(),
                popover.popdown()
            )
        )

        menu_box.append(select_all_button)

        click = Gtk.GestureClick()
        click.set_button(Gdk.BUTTON_SECONDARY)

        click.connect(
            "pressed",
            self.on_right_click,
            popover
        )

        self.terminal.add_controller(click)

    def on_right_click(self, gesture, n_press, x, y, popover):
        rectangle = Gdk.Rectangle()
        rectangle.x = int(x)
        rectangle.y = int(y)
        rectangle.width = 1
        rectangle.height = 1

        popover.set_pointing_to(rectangle)
        popover.popup()

    def on_key_pressed(self, controller, keyval, keycode, state):
        ctrl = bool(state & Gdk.ModifierType.CONTROL_MASK)
        shift = bool(state & Gdk.ModifierType.SHIFT_MASK)

        key = Gdk.keyval_to_lower(keyval)

        if ctrl and shift:
            if key == Gdk.KEY_c:
                self.terminal.copy_clipboard_format(Vte.Format.TEXT)
                return True

            elif key == Gdk.KEY_v:
                self.terminal.paste_clipboard()
                return True

        return False

    def setup_keyboard_shortcuts(self):
        controller = Gtk.EventControllerKey()
        controller.set_propagation_phase(
            Gtk.PropagationPhase.CAPTURE
        )

        controller.connect(
            "key-pressed",
            self.on_key_pressed
        )

        self.terminal.add_controller(controller)

    def launch_shell(self):
        shell = os.environ.get("SHELL", "/bin/sh")

        self.terminal.spawn_async(
            pty_flags=Vte.PtyFlags.DEFAULT,
            working_directory=GLib.get_home_dir(),
            argv=[shell],
            envv=None,
            spawn_flags=GLib.SpawnFlags.DEFAULT,
            child_setup=None,
            timeout=-1,
        )
