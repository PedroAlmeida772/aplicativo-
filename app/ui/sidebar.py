import tkinter as tk


class Sidebar:
    def __init__(self, parent, controller):
        self.parent = parent
        self.controller = controller

        self.frame = tk.Frame(
            self.parent,
            width=200,
            bg="#2c3e50"
        )

        self.frame.pack(side=tk.LEFT, fill=tk.Y)
        self.frame.pack_propagate(False)

        self.create_buttons()

    def create_buttons(self):
        btn_projetos = tk.Button(
            self.frame,
            text="Projetos",
            fg="white",
            bg="#34495e",
            relief="flat",
            command=self.controller.show_projetos
        )
        btn_projetos.pack(fill=tk.X, pady=5, padx=10)

        btn_anotacoes = tk.Button(
            self.frame,
            text="Anotações",
            fg="white",
            bg="#34495e",
            relief="flat",
            command=self.controller.show_anotacoes
        )
        btn_anotacoes.pack(fill=tk.X, pady=5, padx=10)

        btn_configuracoes = tk.Button(
            self.frame,
            text="Configurações",
            fg="white",
            bg="#34495e",
            relief="flat",
            command=self.controller.show_configuracoes
        )
        btn_configuracoes.pack(fill=tk.X, pady=5, padx=10)
