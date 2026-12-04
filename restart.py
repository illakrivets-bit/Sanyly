# Sanyly build source — changes to this file trigger the Windows EXE workflow.
"""Sanyly: safe, consent-based fullscreen demonstration."""
import io
import tkinter as tk
from tkinter import messagebox

import qrcode
from PIL import Image, ImageTk

import main

QR_TARGET = "https://github.com/illakrivets-bit/Sanyly"
COUNTDOWN_SECONDS = 10


class RestartDemo:
    def __init__(self, root):
        self.root = root
        self.remaining = COUNTDOWN_SECONDS
        self.timer_id = None
        self.qr_photo = None

        root.title("Sanyly")
        root.configure(bg="#b00020")
        root.attributes("-fullscreen", True)
        root.bind("<Escape>", self.exit_app)
        root.protocol("WM_DELETE_WINDOW", self.exit_app)

        self.show_consent()

    def clear(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def make_qr(self):
        qr = qrcode.make(QR_TARGET)
        buffer = io.BytesIO()
        qr.save(buffer, format="PNG")
        buffer.seek(0)
        image = Image.open(buffer).convert("RGB")
        image.thumbnail((190, 190))
        self.qr_photo = ImageTk.PhotoImage(image)
        return self.qr_photo

    def show_consent(self):
        self.clear()
        panel = tk.Frame(self.root, bg="#b00020")
        panel.pack(expand=True, fill="both", padx=28, pady=28)

        tk.Label(
            panel, text="SANYLY", font=("Segoe UI", 34, "bold"),
            fg="white", bg="#b00020"
        ).pack(pady=(30, 12))
        tk.Label(
            panel,
            text="Демонстрационный полноэкранный экран",
            font=("Segoe UI", 19), fg="white", bg="#b00020"
        ).pack(pady=8)
        tk.Label(
            panel,
            text="Никакая перезагрузка или изменение настроек Windows не выполняется.",
            font=("Segoe UI", 12), fg="white", bg="#b00020",
            wraplength=760, justify="center"
        ).pack(pady=12)

        tk.Button(
            panel, text="Я согласен — начать демонстрацию",
            font=("Segoe UI", 15, "bold"), command=self.start_demo,
            bg="white", fg="#8b0018", activebackground="#eeeeee",
            relief="flat", padx=22, pady=14
        ).pack(pady=18)
        tk.Button(
            panel, text="Отмена / Выход", command=self.exit_app,
            font=("Segoe UI", 12), bg="#760015", fg="white",
            activebackground="#5e0010", relief="flat", padx=18, pady=10
        ).pack(pady=8)
        tk.Label(
            panel, text="Для выхода в любой момент нажмите Esc",
            font=("Segoe UI", 11), fg="white", bg="#b00020"
        ).pack(side="bottom", pady=16)

    def start_demo(self):
        self.remaining = COUNTDOWN_SECONDS
        self.show_countdown()
        self.tick()

    def show_countdown(self):
        self.clear()
        panel = tk.Frame(self.root, bg="#b00020")
        panel.pack(expand=True, fill="both", padx=24, pady=24)

        tk.Label(
            panel, text="ДЕМОНСТРАЦИЯ", font=("Segoe UI", 30, "bold"),
            fg="white", bg="#b00020"
        ).pack(pady=(22, 12))
        tk.Label(
            panel, text="🙂", font=("Segoe UI Emoji", 54),
            fg="white", bg="#b00020"
        ).pack(pady=4)

        self.counter = tk.Label(
            panel, text="", font=("Segoe UI", 44, "bold"),
            fg="white", bg="#b00020"
        )
        self.counter.pack(pady=8)

        try:
            photo = self.make_qr()
            tk.Label(panel, image=photo, bg="white").pack(pady=8)
            tk.Label(
                panel, text="QR-код ведёт на репозиторий проекта",
                font=("Segoe UI", 10), fg="white", bg="#b00020"
            ).pack(pady=4)
        except Exception:
            tk.Label(
                panel, text=QR_TARGET, font=("Segoe UI", 10),
                fg="white", bg="#b00020"
            ).pack(pady=8)

        tk.Button(
            panel, text="Отменить и выйти", command=self.exit_app,
            font=("Segoe UI", 13), bg="white", fg="#8b0018",
            relief="flat", padx=20, pady=10
        ).pack(pady=18)
        tk.Label(
            panel, text="Esc — немедленный выход",
            font=("Segoe UI", 11), fg="white", bg="#b00020"
        ).pack(side="bottom", pady=12)

    def tick(self):
        self.counter.config(text=f"Завершение демонстрации через: {self.remaining}")
        if self.remaining <= 0:
            self.timer_id = None
            self.show_main()
            return
        self.remaining -= 1
        self.timer_id = self.root.after(1000, self.tick)

    def show_main(self):
        self.clear()
        self.root.attributes("-fullscreen", False)
        self.root.geometry("620x360")
        self.root.configure(bg="#171717")
        main.launch_main(self.root, self.exit_app)

    def exit_app(self, _event=None):
        if self.timer_id is not None:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None
        self.root.destroy()


if __name__ == "__main__":
    window = tk.Tk()
    RestartDemo(window)
    window.mainloop()
