import tkinter as tk
from tkinter import ttk, messagebox
from gui.base import TelaBase
from gui.menu import TelaMenu
from core.models.produto import Produto
from core.models.estoque import Estoque
from core.models.mov_estoque import MovimentacaoEstoque

class TelaProdutos(TelaBase):
    def __init__(self):
        super().__init__("Cadastro e Estoque de Produtos")
        self._criar_interface()
        self.carregar_produtos()
        self.state("zoomed")

    def _criar_interface(self):
        container = tk.Frame(self, bg="#f4f4f4")
        container.pack(expand=True)

        form_frame = tk.Frame(container, pady=10, bg="#f4f4f4")
        form_frame.pack()

        tk.Label(form_frame, text="Nome:").grid(row=0, column=0, sticky="e")
        self.entry_nome = tk.Entry(form_frame, width=40)
        self.entry_nome.grid(row=0, column=1, padx=5)

        tk.Label(form_frame, text="Código de Barras:").grid(row=1, column=0, sticky="e")
        self.entry_codigo = tk.Entry(form_frame, width=40)
        self.entry_codigo.grid(row=1, column=1, padx=5)

        tk.Label(form_frame, text="Categoria:").grid(row=2, column=0, sticky="e")
        self.entry_categoria = tk.Entry(form_frame, width=40)
        self.entry_categoria.grid(row=2, column=1, padx=5)

        tk.Label(form_frame, text="Preço Unitário:").grid(row=3, column=0, sticky="e")
        self.entry_preco = tk.Entry(form_frame, width=40)
        self.entry_preco.grid(row=3, column=1, padx=5)

        botoes_frame = tk.Frame(container, pady=5, bg="#f4f4f4")
        botoes_frame.pack()

        tk.Button(botoes_frame, text="Cadastrar", bg="green", fg="white", command=self.cadastrar).pack(side=tk.LEFT, padx=5)
        tk.Button(botoes_frame, text="Atualizar", command=self.atualizar).pack(side=tk.LEFT, padx=5)
        tk.Button(botoes_frame, text="Excluir", command=self.excluir).pack(side=tk.LEFT, padx=5)
        tk.Button(botoes_frame, text="Limpar", command=self.limpar).pack(side=tk.LEFT, padx=5)
        tk.Button(botoes_frame, text="Voltar ao Menu", command=self.voltar_menu).pack(side=tk.LEFT, padx=5)

        colunas = ("ID", "Nome", "Código de Barras", "Categoria", "Preço Unitário", "Quantidade")
        self.tree = ttk.Treeview(container, columns=colunas, show="headings", height=8)
        for col in colunas:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)
        self.tree.pack(pady=10)
        self.tree.bind("<<TreeviewSelect>>", self.selecionar_produto)

        estoque_frame = tk.LabelFrame(container, text="Controle de Estoque", padx=10, pady=10)
        estoque_frame.pack(pady=10)

        tk.Label(estoque_frame, text="Quantidade:").grid(row=0, column=0)
        self.entry_quantidade = tk.Entry(estoque_frame, width=10)
        self.entry_quantidade.grid(row=0, column=1, padx=5)

        tk.Button(estoque_frame, text="Adicionar", command=self.adicionar_estoque).grid(row=0, column=2, padx=5)
        tk.Button(estoque_frame, text="Remover", command=self.remover_estoque).grid(row=0, column=3, padx=5)

        self.historico = ttk.Treeview(container, columns=("Tipo", "Qtd", "Data"), show="headings", height=6)
        for col in ("Tipo", "Qtd", "Data"):
            self.historico.heading(col, text=col)
            self.historico.column(col, width=150)
        self.historico.pack(pady=10)

    def carregar_produtos(self):
        self.tree.delete(*self.tree.get_children())
        for p in Produto.listar_com_estoque():
            self.tree.insert("", tk.END, values=p)

    def selecionar_produto(self, event):
        item = self.tree.focus()
        if not item:
            return
        valores = self.tree.item(item, 'values')
        self.id_produto = valores[0]
        self.entry_nome.delete(0, tk.END)
        self.entry_nome.insert(0, valores[1])
        self.entry_codigo.delete(0, tk.END)
        self.entry_codigo.insert(0, valores[2])
        self.entry_categoria.delete(0, tk.END)
        self.entry_categoria.insert(0, valores[3])
        self.entry_preco.delete(0, tk.END)
        self.entry_preco.insert(0, valores[4])
        self.entry_quantidade.delete(0, tk.END)
        self.carregar_movimentacoes(valores[0])

    def carregar_movimentacoes(self, id_produto):
        self.historico.delete(*self.historico.get_children())
        for mov in MovimentacaoEstoque.listar(id_produto):
            self.historico.insert("", tk.END, values=mov)

    def cadastrar(self):
        nome = self.entry_nome.get()
        codigo = self.entry_codigo.get()
        categoria = self.entry_categoria.get()
        preco = self.entry_preco.get()

        if not nome or not preco:
            return messagebox.showwarning("Atenção", "Preencha todos os campos obrigatórios.")

        produto = Produto(None, nome, codigo, categoria, float(preco))
        id_produto = produto.salvar()
        Estoque.inicializar(id_produto)
        self.carregar_produtos()
        self.limpar()

    def atualizar(self):
        if not hasattr(self, 'id_produto'):
            return messagebox.showwarning("Atenção", "Selecione um produto.")
        nome = self.entry_nome.get()
        codigo = self.entry_codigo.get()
        categoria = self.entry_categoria.get()
        preco = self.entry_preco.get()

        produto = Produto(self.id_produto, nome, codigo, categoria, float(preco))
        produto.atualizar()
        self.carregar_produtos()
        self.limpar()

    def excluir(self):
        if not hasattr(self, 'id_produto'):
            return messagebox.showwarning("Atenção", "Selecione um produto.")
        if messagebox.askyesno("Confirmação", "Deseja excluir este produto?"):
            Produto.excluir(self.id_produto)
            self.carregar_produtos()
            self.limpar()

    def adicionar_estoque(self):
        if not hasattr(self, 'id_produto'):
            return messagebox.showwarning("Atenção", "Selecione um produto.")
        try:
            qtd = int(self.entry_quantidade.get())
        except ValueError:
            return messagebox.showerror("Erro", "Informe uma quantidade válida.")
        if Estoque.adicionar(self.id_produto, qtd):
            self.carregar_produtos()
            self.carregar_movimentacoes(self.id_produto)
            self.entry_quantidade.delete(0, tk.END)
        else:
            messagebox.showerror("Erro", "Não foi possível adicionar ao estoque.")

    def remover_estoque(self):
        if not hasattr(self, 'id_produto'):
            return messagebox.showwarning("Atenção", "Selecione um produto.")
        try:
            qtd = int(self.entry_quantidade.get())
        except ValueError:
            return messagebox.showerror("Erro", "Informe uma quantidade válida.")
        if Estoque.remover(self.id_produto, qtd):
            self.carregar_produtos()
            self.carregar_movimentacoes(self.id_produto)
            self.entry_quantidade.delete(0, tk.END)
        else:
            messagebox.showerror("Erro", "Estoque insuficiente para remover.")

    def limpar(self):
        self.entry_nome.delete(0, tk.END)
        self.entry_codigo.delete(0, tk.END)
        self.entry_categoria.delete(0, tk.END)
        self.entry_preco.delete(0, tk.END)
        self.entry_quantidade.delete(0, tk.END)
        self.id_produto = None
        self.historico.delete(*self.historico.get_children())

    def voltar_menu(self):
        self.destroy()
        TelaMenu().mainloop()
