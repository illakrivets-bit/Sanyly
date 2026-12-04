"""Main screen opened after the user accepts and the demo timer completes."""
import tkinter as tk


def launch_main(root, exit_callback):
    root.title("Sanyly — Main")
    root.configure(bg="#171717")
    root.geometry("620x360")
    root.resizable(False, False)

    tk.Label(
        root, text="SANYLY", font=("Segoe UI", 28, "bold"),
        fg="white", bg="#171717"
    ).pack(pady=(70, 12))
    tk.Label(
        root, text="Main module is running.",
        font=("Segoe UI", 15), fg="#dddddd", bg="#171717"
    ).pack(pady=8)
    tk.Label(
        root, text="This is a local demo. Windows settings were not changed.",
        font=("Segoe UI", 10), fg="#aaaaaa", bg="#171717"
    ).pack(pady=6)
    tk.Button(
        root, text="Close", command=exit_callback,
        font=("Segoe UI", 12), bg="white", fg="#171717",
        relief="flat", padx=24, pady=9
    ).pack(pady=28)
