# Chatty

**A simple terminal emulator for Linux, built with Python, GTK4 and VTE.**

Chatty is a lightweight terminal emulator project focused on providing a straightforward terminal experience with a clean GTK interface.

Currently in its early development stage, Chatty aims to grow into a customizable terminal emulator with its own features and identity.

# WARNING: I don't recommend this to be used in daily driver as it is still unstable and not fully polished yet


## Features

- GTK4 graphical interface.
- VTE terminal emulation.
- Automatic shell detection through the `$SHELL` environment variable.
- Right-click context menu.
  - Copy
  - Paste
  - Select All
- Keyboard shortcuts.
  - `Ctrl + Shift + C` — Copy
  - `Ctrl + Shift + V` — Paste
- Unicode character support.
- Interactive terminal applications.
- Custom application icon.

## Requirements

Chatty currently requires:

- Linux
- Python 3
- GTK4
- PyGObject
- VTE 3.91

## Installation

### Debian-based distributions

Download the latest `.deb` package from the GitHub Releases page.

Install it using:

```bash
sudo apt install ./chatty_0.1-1_all.deb
```

### Uninstalling

```bash
sudo apt remove chatty
```

## Building from Source

Clone the repository:

```bash
git clone https://github.com/Redzd/chatty.git
cd chatty
```

Install the required dependencies using your distribution's package manager.

Run Chatty:

```bash
python3 main.py
```

### Building a Debian package

Install the Debian packaging tools:

```bash
sudo apt install debhelper dpkg-dev
```

Build the package:

```bash
dpkg-buildpackage -us -uc -b
```

The resulting `.deb` package will be generated in the parent directory.

## Project Structure

```text
chatty/
├── debian/
│   ├── changelog
│   ├── control
│   ├── copyright
│   ├── install
│   ├── rules
│   └── source/
│       └── format
├── packaging/
│   ├── chatty
│   ├── chatty.desktop
│   └── chatty.svg
├── LICENSE
├── main.py
├── terminal.py
└── README.md
```

## Development Status

**Current version: 0.1 — Dahliah**

Chatty is currently in its initial development stage.

Planned improvements include:

- More customization options.
- Additional terminal features.
- Improved application integration.
- Further usability and stability improvements.

These are development goals, not currently supported features.

## License

Chatty is licensed under the [MIT License](LICENSE).

Copyright © 2026 Red.
