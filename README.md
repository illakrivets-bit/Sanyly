# Sanyly

Sanyly is a small Windows fullscreen demonstration built with Python and Tkinter.

## What it does
- Shows a consent screen before starting.
- Displays a red fullscreen demo with a QR code to this repository.
- Runs a 10-second on-screen countdown.
- Opens the separate `main.py` module after the countdown.
- Exits with **Esc** or the visible Cancel/Exit button.

## Safety
This project is a visual demo only. It does **not** reboot or shut down Windows, lock input, hide system security tools, change registry settings, or configure automatic startup.

## Build locally
1. Install Python 3.
2. Run `build.bat`.
3. Find the one-file executable at `dist/RestartProject.exe`.

The build script checks Python and installs PyInstaller and the QR-code dependency if needed.

## Download the EXE from GitHub Actions
After a push to `main`, open the repository's **Actions** tab, select the latest **Build Windows EXE** run, and download the `RestartProject-Windows` artifact. You can also start a build manually with **Run workflow**.

The artifact is a ZIP containing `RestartProject.exe`. GitHub Actions artifacts are retained for 14 days.
