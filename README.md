# dusk

A simple terminal-based disk usage analyzer written in Python using Textual.

I built dusk as a small project to explore TUIs and filesystem operations in Python. It helps you figure out what's taking up space on your disk without leaving the terminal.

<img width="1919" height="1079" alt="image" src="https://github.com/user-attachments/assets/1f7c43a7-8cc5-42c6-af22-385485c378ff" />

## Features

* Files and directories sorted by size
* Navigation between directories
* Background scanning to keep the UI responsive
* Basic permission error handling

## Installation

Using uv:

```bash
uv tool install dusk-tui
```

Or using pip:

```bash
pip install dusk-tui
```

You can also install it from source by running `uv tool install .` from the project directory.

## Usage

Open a terminal in any directory and run:

```bash
dusk
```

## Controls

| Key | Action |
|---|---|
| ↑/↓ | Navigation |
| Enter | Open Directory |
| Backspace | Go Back |
| R | Rescan Directory |
| Q | Quit |

It's a small project and isn't meant to replace more advanced disk usage tools. Just something useful I wanted to build.