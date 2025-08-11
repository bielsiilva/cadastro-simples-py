import tkinter as tk
from tkinter import ttk, messagebox
from gui.base import TelaBase
from gui.menu import TelaMenu
from core.models.cliente import Cliente

class TelaClientes(TelaBase):
    def __init__(self):
        super().__init__("Cadastro e Consulta de Clientes")
        self._criar_interface()
        self.carregar_clientes()
        self.state("zoomed")  # tela cheia


    def _criar_interface(self):
        # Tabela
        colunas = ("CPF", "Nome", "Telefone", "Email")
        self.tree = ttk.Treeview(self, columns=colunas, show='headings', height=10)
        for col in colunas:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)
        self.tree.pack(padx=10, pady=10)
        self.tree.bind("<<TreeviewSelect>>", self.selecionar_cliente)

        # Formulário
        frame = tk.Frame(self)
        frame.pack(pady=10)

        tk.Label(frame, text="CPF:").grid(row=0, column=0, sticky="e")
        self.entry_cpf = tk.Entry(frame)
        self.entry_cpf.grid(row=0, column=1, padx=5)

        tk.Label(frame, text="Nome:").grid(row=1, column=0, sticky="e")
        self.entry_nome = tk.Entry(frame)
        self.entry_nome.grid(row=1, column=1, padx=5)

        tk.Label(frame, text="Telefone:").grid(row=2, column=0, sticky="e")
        self.entry_telefone = tk.Entry(frame)
        self.entry_telefone.grid(row=2, column=1, padx=5)

        tk.Label(frame, text="Email:").grid(row=3, column=0, sticky="e")
        self.entry_email = tk.Entry(frame)
        self.entry_email.grid(row=3, column=1, padx=5)

        # Botões
        frame_botoes = tk.Frame(self)
        frame_botoes.pack(pady=5)

        tk.Button(frame_botoes, text="Cadastrar", bg="green", fg="white", width=12, command=self.cadastrar).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botoes, text="Atualizar", width=12, command=self.atualizar).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botoes, text="Excluir", width=12, command=self.excluir).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botoes, text="Recarregar", width=12, command=self.carregar_clientes).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botoes, text="Limpar", width=12, command=self.limpar).pack(side=tk.LEFT, padx=5)

        # Voltar ao menu
        tk.Button(self, text="Voltar ao Menu", command=self.voltar_menu, bg="lightgray").pack(pady=10)

    def carregar_clientes(self):
        self.tree.delete(*self.tree.get_children())
        for cliente in Cliente.listar():
            self.tree.insert("", tk.END, values=(cliente.cpf, cliente.nome, cliente.telefone, cliente.email))

    def cadastrar(self):
        cpf = self.entry_cpf.get().strip()
        nome = self.entry_nome.get().strip()
        telefone = self.entry_telefone.get().strip()
        email = self.entry_email.get().strip()

        if not cpf or not nome:
            return messagebox.showwarning("Atenção", "CPF e Nome são obrigatórios.")

        if Cliente.buscar(cpf):
            return messagebox.showerror("Erro", "Cliente já cadastrado.")

        Cliente(cpf, nome, telefone, email).salvar()
        messagebox.showinfo("Sucesso", "Cliente cadastrado.")
        self.carregar_clientes()
        self.limpar()

    def atualizar(self):
        cpf = self.entry_cpf.get().strip()
        nome = self.entry_nome.get().strip()
        telefone = self.entry_telefone.get().strip()
        email = self.entry_email.get().strip()

        Cliente(cpf, nome, telefone, email).atualizar()
        messagebox.showinfo("Sucesso", "Cliente atualizado.")
        self.carregar_clientes()
        self.limpar()

    def excluir(self):
        item = self.tree.focus()
        if not item:
            return messagebox.showwarning("Seleção", "Selecione um cliente.")
        cpf = self.tree.item(item, 'values')[0]
        if messagebox.askyesno("Confirmação", f"Deseja excluir o cliente {cpf}?"):
            Cliente.excluir(cpf)
            self.carregar_clientes()
            self.limpar()

    def selecionar_cliente(self, event):
        item = self.tree.focus()
        if not item:
            return
        valores = self.tree.item(item, 'values')
        self.entry_cpf.delete(0, tk.END)
        self.entry_nome.delete(0, tk.END)
        self.entry_telefone.delete(0, tk.END)
        self.entry_email.delete(0, tk.END)
        self.entry_cpf.insert(0, valores[0])
        self.entry_nome.insert(0, valores[1])
        self.entry_telefone.insert(0, valores[2])
        self.entry_email.insert(0, valores[3])
        self.entry_cpf.config(state='disabled')

    def limpar(self):
        self.entry_cpf.config(state='normal')
        self.entry_cpf.delete(0, tk.END)
        self.entry_nome.delete(0, tk.END)
        self.entry_telefone.delete(0, tk.END)
        self.entry_email.delete(0, tk.END)

    def voltar_menu(self):
        self.destroy()
        TelaMenu().mainloop()
