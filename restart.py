"""Sanyly: visible BSOD-style demo with a manual reboot checker.

No real reboot, input blocking, hidden startup, or Windows setting changes.
After consenting, restart Windows manually, then run the EXE with --check.
"""
import importlib

# ---------- MAIN ----------
import main  # bundled into the EXE; intentionally empty
import json
import os
import sys
import time
import tkinter as tk
from tkinter import messagebox
from pathlib import Path

MARKER_DIR = Path(os.environ.get("LOCALAPPDATA", Path.home())) / "Sanyly"
MARKER_FILE = MARKER_DIR / "restart_request.json"
RED = "#b00020"
WHITE = "#ffffff"


# ---------- CHECKER ----------
def windows_boot_time():
    """Return estimated Windows boot time as Unix seconds."""
    if sys.platform != "win32":
        raise OSError("Проверка доступна только в Windows.")
    import ctypes
    uptime_ms = ctypes.windll.kernel32.GetTickCount64()
    return time.time() - (uptime_ms / 1000.0)


# ---------- СОГЛАСИЕ ----------
def save_restart_request():
    MARKER_DIR.mkdir(parents=True, exist_ok=True)
    data = {"requested_at": time.time(), "version": 1}
    MARKER_FILE.write_text(json.dumps(data), encoding="utf-8")


def check_restart():
    if not MARKER_FILE.exists():
        messagebox.showinfo(
            "Sanyly Checker",
            "Нет сохранённого запроса. Сначала откройте обычный режим "
            "и подтвердите демонстрацию."
        )
        return

    try:
        data = json.loads(MARKER_FILE.read_text(encoding="utf-8"))
        requested_at = float(data["requested_at"])
        boot_time = windows_boot_time()
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
        messagebox.showerror("Sanyly Checker", f"Не удалось выполнить проверку:\n{exc}")
        return

    if boot_time > requested_at + 3:
        try:
            MARKER_FILE.unlink()
        except OSError:
            pass
        messagebox.showinfo(
            "Sanyly Checker",
            "Обнаружена загрузка Windows, произошедшая после сохранения запроса.\n"
            "Проверка пройдена. Открывается пустой Main.py."
        )
        # Main.py intentionally contains no code. Importing it has no side effects.
        importlib.reload(main)
    else:
        messagebox.showwarning(
            "Sanyly Checker",
            "Новая загрузка Windows после запроса не обнаружена.\n"
            "Main.py не активирован."
        )


# ---------- КОМПОНЕНТЫ ----------
class RestartDemo:
    def __init__(self, root):
        self.root = root
        root.title("Sanyly — BSOD Demo")
        root.configure(bg=RED)
        root.attributes("-fullscreen", True)
        root.bind("<Escape>", self.exit_app)
        root.protocol("WM_DELETE_WINDOW", self.exit_app)
        self.show_bsod()

    def clear(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def show_bsod(self):
        self.clear()
        panel = tk.Frame(self.root, bg=RED)
        panel.pack(expand=True, fill="both", padx=48, pady=32)

        tk.Label(panel, text=":(", font=("Segoe UI", 76),
                 fg=WHITE, bg=RED).pack(pady=(10, 4))
        tk.Label(panel, text="SANYLY", font=("Segoe UI", 30, "bold"),
                 fg=WHITE, bg=RED).pack(pady=6)
        tk.Label(
            panel,
            text="Демонстрационный экран. Это не системная ошибка Windows.",
            font=("Segoe UI", 17), fg=WHITE, bg=RED,
            wraplength=850, justify="center"
        ).pack(pady=12)
        tk.Label(
            panel,
            text="Сохраните открытые документы перед ручной перезагрузкой.",
            font=("Segoe UI", 13), fg=WHITE, bg=RED
        ).pack(pady=8)

        tk.Button(
            panel, text="СОГЛАСЕН — СОХРАНИТЬ ЗАПРОС",
            command=self.consent, font=("Segoe UI", 15, "bold"),
            bg=WHITE, fg=RED, relief="flat", padx=24, pady=14
        ).pack(pady=18)
        tk.Button(
            panel, text="Checker — проверить после ручной перезагрузки",
            command=self.open_checker_help, font=("Segoe UI", 12),
            bg="#790016", fg=WHITE, relief="flat", padx=18, pady=10
        ).pack(pady=8)
        tk.Button(
            panel, text="ВЫХОД", command=self.exit_app,
            font=("Segoe UI", 12), bg="#790016", fg=WHITE,
            relief="flat", padx=24, pady=10
        ).pack(pady=8)
        tk.Label(panel, text="Esc — выход в любой момент",
                 font=("Segoe UI", 11), fg=WHITE, bg=RED).pack(side="bottom", pady=12)

    # ---------- СОГЛАСИЕ ----------
    def consent(self):
        if not messagebox.askyesno(
            "Согласие",
            "Вы согласны сохранить запрос для проверки после ручной "
            "перезагрузки Windows?\n\nПрограмма сама компьютер не перезагружает."
        ):
            return
        try:
            save_restart_request()
        except OSError as exc:
            messagebox.showerror("Ошибка", f"Не удалось сохранить запрос:\n{exc}")
            return
        messagebox.showinfo(
            "Запрос сохранён",
            "Запрос сохранён.\n\nТеперь при желании перезагрузите Windows "
            "обычным способом. После входа запустите этот EXE с параметром --check."
        )

    def open_checker_help(self):
        messagebox.showinfo(
            "Sanyly Checker",
            "После ручной перезагрузки запустите проверку командой:\n\n"
            'RestartProject.exe --check\n\n'
            "Checker сообщит, обнаружена ли новая загрузка Windows."
        )

    # ---------- ВЫХОД ----------
    def exit_app(self, _event=None):
        self.root.destroy()


# ---------- ЗАПУСК ----------
if __name__ == "__main__":
    if "--check" in sys.argv:
        checker_root = tk.Tk()
        checker_root.withdraw()
        check_restart()
        checker_root.destroy()
    else:
        window = tk.Tk()
        RestartDemo(window)
        window.mainloop()
