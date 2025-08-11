import tkinter as tk
from tkinter import ttk, messagebox
from gui.base import TelaBase
from gui.menu import TelaMenu
from core.models.funcionario import Funcionario

class TelaFuncionarios(TelaBase):
    def __init__(self):
        super().__init__("Cadastro de Funcionários")
        self.state("zoomed")
        self._criar_interface()
        self.carregar_funcionarios()

    def _criar_interface(self):
        centro = tk.Frame(self)
        centro.place(relx=0.5, rely=0.45, anchor="center")

        self.tree = ttk.Treeview(centro, columns=("ID", "Nome", "Login"), show="headings", height=8)
        for col in ("ID", "Nome", "Login"):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)
        self.tree.grid(row=0, column=0, columnspan=3, pady=10)
        self.tree.bind("<<TreeviewSelect>>", self.selecionar)

        campos = [("Nome:", "nome"), ("Login:", "login"), ("Senha:", "senha")]
        self.entries = {}
        for i, (label, nome) in enumerate(campos):
            tk.Label(centro, text=label).grid(row=i+1, column=0, sticky="e", padx=5, pady=5)
            entry = tk.Entry(centro, width=30, show="*" if nome == "senha" else "")
            entry.grid(row=i+1, column=1, padx=5, pady=5, sticky="w")
            self.entries[nome] = entry

            
        botoes = [
            ("Cadastrar", self.cadastrar, "#007bff", "white"),
            ("Atualizar", self.atualizar, "#6c757d", "white"),
            ("Excluir", self.excluir, "#6c757d", "white"),
            ("Recarregar", self.carregar_funcionarios, "#6c757d", "black"),
            ("Limpar", self.limpar, "#6c757d", "black"),
            ("Voltar ao Menu", self.voltar_menu, "#6c757d", "black"),
        ]

        for i, (txt, cmd, bg, fg) in enumerate(botoes):
            tk.Button(centro, text=txt, command=cmd, bg=bg, fg=fg, width=15).grid(row=5+i//3, column=i % 3, padx=5, pady=10)

            

    def carregar_funcionarios(self):
        self.tree.delete(*self.tree.get_children())
        for f in Funcionario.listar():
            self.tree.insert("", tk.END, values=(f.id_func, f.nome, f.login))

    def cadastrar(self):
        nome = self.entries['nome'].get().strip()
        login = self.entries['login'].get().strip()
        senha = self.entries['senha'].get().strip()
        if not nome or not login or not senha:
            return messagebox.showwarning("Atenção", "Preencha todos os campos.")
        if Funcionario.buscar_por_login(login):
            return messagebox.showerror("Erro", "Login já existente.")
        Funcionario(None, nome, login, senha).salvar()
        self.carregar_funcionarios()
        self.limpar()

    def atualizar(self):
        item = self.tree.focus()
        if not item:
            return
        id_func = self.tree.item(item, 'values')[0]
        nome = self.entries['nome'].get().strip()
        login = self.entries['login'].get().strip()
        senha = self.entries['senha'].get().strip()
        if not nome or not login:
            return messagebox.showwarning("Atenção", "Preencha nome e login.")
        Funcionario(id_func, nome, login, senha).atualizar()
        self.carregar_funcionarios()

    def excluir(self):
        item = self.tree.focus()
        if not item:
            return
        id_func = self.tree.item(item, 'values')[0]
        if messagebox.askyesno("Confirmação", "Deseja excluir este funcionário?"):
            Funcionario.excluir(id_func)
            self.carregar_funcionarios()
            self.limpar()

    def selecionar(self, event):
        item = self.tree.focus()
        if not item:
            return
        valores = self.tree.item(item, 'values')
        self.entries['nome'].delete(0, tk.END)
        self.entries['login'].delete(0, tk.END)
        self.entries['senha'].delete(0, tk.END)
        self.entries['nome'].insert(0, valores[1])
        self.entries['login'].insert(0, valores[2])

    def limpar(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)

    def voltar_menu(self):
        self.destroy()
        TelaMenu().mainloop()
