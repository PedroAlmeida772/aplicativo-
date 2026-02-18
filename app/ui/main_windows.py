import tkinter as tk
from app.ui.sidebar import Sidebar
from app.ui.footer import Footer


class MainWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Meu App")
        self.root.geometry("900x600")

        # Sidebar
        self.sidebar = Sidebar(self.root, self)

        # Conteúdo principal
        self.main_content = tk.Frame(self.root, bg="#1D1436")
        self.main_content.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Footer
        self.footer = Footer(self.root)

        # Tela inicial
        self.show_projetos()

    def clear_main_content(self):
        for widget in self.main_content.winfo_children():
            widget.destroy()

    def show_projetos(self):
        self.clear_main_content()

        self.projetos = []

        titulo = tk.Label(
            self.main_content,
            text="Projetos",
            bg="#1D1436",
            fg="white",
            font=("Arial", 24)
        )
        titulo.pack(pady=20)

        self.entry_projeto = tk.Entry(
            self.main_content, 
            width=40
            )
        self.entry_projeto.pack(pady=10)

        btn_adicionar = tk.Button(
            self.main_content,
            text="Adicionar Projeto",
            command=self.adicionar_projeto
        )
        btn_adicionar.pack(pady=10)

        self.lista_frame = tk.Frame(self.main_content, bg="#1D1436")
        self.lista_frame.pack(fill=tk.BOTH, expand=True, pady=20)

    def show_anotacoes(self):
        self.clear_main_content()

        label = tk.Label(
            self.main_content,
            text="Tela de Anotações",
            bg="#1D1436",
            fg="white",
            font=("Arial", 24)
        )
        label.pack(pady=50)

    def show_configuracoes(self):
        self.clear_main_content()

        label = tk.Label(
            self.main_content,
            text="Tela de Configurações",
            bg="#1D1436",
            fg="white",
            font=("Arial", 24)
        )
        label.pack(pady=50)

    def adicionar_projeto(self):
        nome = self.entry_projeto.get()

        if nome.strip() == "":
            return
        
        self.projetos.append(nome)
        self.entry_projeto.delete(0, tk.END)

        self.atualizar_lista_projetos()

    def remover_projeto(self, index):
        del self.projetos[index]
        self.atualizar_lista_projetos()

def atualizar_lista_projetos(self):
    for widget in self.lista_frame.winfo_children():
        widget.destroy()

    for index, projeto in enumerate(self.projetos):

        card = tk.Frame(
            self.lista_frame,
            bg="#35356b",
            bd=0,
            highlightbackground="#4b4bb7",
            highlightthickness=1
        )
        card.pack(fill=tk.X, pady=12, padx=60)

        card.pack_propagate(False)
        card.configure(height=60)

        nome_label = tk.Label(
            card,
            text=projeto,
            bg="#35356b",
            fg="white",
            font=("Arial", 14, "bold")
        )
        nome_label.pack(side=tk.LEFT, padx=20)

        btn_excluir = tk.Button(
            card,
            text="Excluir",
            bg="#e74c3c",
            fg="white",
            relief="flat",
            font=("Arial", 10, "bold"),
            cursor="hand2",
            command=lambda i=index: self.remover_projeto(i)
        )
        btn_excluir.pack(side=tk.RIGHT, padx=20)
