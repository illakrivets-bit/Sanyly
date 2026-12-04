import tkinter as tk

root = tk.Tk()

for key in ["<Win>", "<Alt-F4>", "<Escape>", "<Ctrl + Alt + Delete>", "<Ctrl + Shift + Esc>", "<Alt+Tab>", "<Win + E>", "<Alt+Tab>", "<Win + L>":
    root.bind_all(key, lambda e: "break")

root.mainloop()

root.overrideredirect(True)
root.attributes("-fullscreen", True)

root.bind_all("<Motion>", lambda e: "break")
root.bind_all("<Button>", lambda e: "break")
