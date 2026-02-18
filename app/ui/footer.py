import tkinter as tk


class Footer:
    def __init__(self, parent):
        self.parent = parent

        self.frame = tk.Frame(
            self.parent,
            height=40,
            bg="#111111"
        )

        self.frame.pack(side=tk.BOTTOM, fill=tk.X)
        self.frame.pack_propagate(False)

        label = tk.Label(
            self.frame,
            text="Meu App v0.1",
            fg="white",
            bg="#111111"
        )
        label.pack(pady=10)
