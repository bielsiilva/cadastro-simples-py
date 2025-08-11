import tkinter as tk
from tkinter import ttk, messagebox
from gui.base import TelaBase
from gui.menu import TelaMenu
from core.models.produto import Produto
from core.models.venda import Venda
from core.models.item_venda import ItemVenda
from core.models.estoque import Estoque
from core.models.cliente import Cliente
from core.models.caixa import Caixa
from core import sessao
from core.models.nota_fiscal import NotaFiscal

class TelaVendas(TelaBase):
    def __init__(self):
        super().__init__("Vendas")
        self.produtos = Produto.listar_com_estoque()
        self.carrinho = []
        self.cliente = None
        self._criar_interface()
        self.state("zoomed")

    def _criar_interface(self):
        container = tk.Frame(self, bg="#f4f4f4")
        container.pack(expand=True)

        frame_cliente = tk.Frame(container)
        frame_cliente.pack(pady=5)
        tk.Label(frame_cliente, text="CPF do Cliente (opcional):").pack(side=tk.LEFT)
        self.entry_cpf = tk.Entry(frame_cliente)
        self.entry_cpf.pack(side=tk.LEFT, padx=5)
        tk.Button(frame_cliente, text="Buscar Cliente", command=self.buscar_cliente).pack(side=tk.LEFT)
        self.label_nome_cliente = tk.Label(frame_cliente, text="")
        self.label_nome_cliente.pack(side=tk.LEFT, padx=10)

        frame_top = tk.Frame(container, pady=10)
        frame_top.pack()
        tk.Label(frame_top, text="Forma de pagamento:").pack(side=tk.LEFT)
        self.forma_pagamento = tk.StringVar(value="dinheiro")
        for forma in ["dinheiro", "cartao", "pix"]:
            tk.Radiobutton(frame_top, text=forma.capitalize(), variable=self.forma_pagamento, value=forma).pack(side=tk.LEFT, padx=5)

        frame_busca = tk.Frame(container)
        frame_busca.pack()
        tk.Label(frame_busca, text="Buscar produto (nome ou código de barras):").pack(side=tk.LEFT)
        self.entry_busca = tk.Entry(frame_busca)
        self.entry_busca.pack(side=tk.LEFT, padx=5)
        tk.Button(frame_busca, text="Buscar", command=self.buscar_produtos).pack(side=tk.LEFT)
        tk.Button(frame_busca, text="Recarregar", command=self.carregar_produtos).pack(side=tk.LEFT)

        colunas_prod = ("ID", "Nome", "Preço", "Qtd Estoque")
        self.tree_prod = ttk.Treeview(container, columns=colunas_prod, show="headings", height=7)
        for col in colunas_prod:
            self.tree_prod.heading(col, text=col)
            self.tree_prod.column(col, width=150)
        self.tree_prod.pack(pady=5)

        tk.Label(container, text="Carrinho").pack()
        colunas_carrinho = ("ID", "Nome", "Qtd", "Subtotal")
        self.tree_carrinho = ttk.Treeview(container, columns=colunas_carrinho, show="headings", height=7)
        for col in colunas_carrinho:
            self.tree_carrinho.heading(col, text=col)
            self.tree_carrinho.column(col, width=150)
        self.tree_carrinho.pack(pady=5)

        frame_qtd = tk.Frame(container)
        frame_qtd.pack(pady=5)
        tk.Label(frame_qtd, text="Quantidade:").pack(side=tk.LEFT)
        self.entry_qtd = tk.Entry(frame_qtd, width=5)
        self.entry_qtd.pack(side=tk.LEFT, padx=5)
        tk.Button(frame_qtd, text="Adicionar", command=self.adicionar_ao_carrinho).pack(side=tk.LEFT)

        self.label_total = tk.Label(container, text="Total: R$ 0.00", font=("Arial", 14))
        self.label_total.pack(pady=10)

        frame_botoes = tk.Frame(container, pady=5)
        frame_botoes.pack()
        tk.Button(frame_botoes, text="Cancelar", command=self.cancelar).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botoes, text="Finalizar Venda", bg="green", fg="white", command=self.finalizar).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botoes, text="Voltar ao Menu", bg="lightgray", command=self.voltar_menu).pack(side=tk.LEFT, padx=5)

        self.carregar_produtos()

    def buscar_cliente(self):
        cpf = self.entry_cpf.get().strip()
        if not cpf:
            self.label_nome_cliente.config(text="")
            self.cliente = None
            return
        cliente = Cliente.buscar(cpf)
        if cliente:
            self.cliente = cliente
            self.label_nome_cliente.config(text=f"Cliente: {cliente.nome}")
        else:
            self.cliente = None
            self.label_nome_cliente.config(text="Cliente não encontrado.")

    def carregar_produtos(self):
        self.produtos = Produto.listar_com_estoque()
        self.tree_prod.delete(*self.tree_prod.get_children())
        for p in self.produtos:
            self.tree_prod.insert("", tk.END, values=(p[0], p[1], f"{p[4]:.2f}", p[5]))

    def buscar_produtos(self):
        termo = self.entry_busca.get().strip()
        self.produtos = Produto.buscar_com_estoque(termo)
        self.tree_prod.delete(*self.tree_prod.get_children())
        for p in self.produtos:
            self.tree_prod.insert("", tk.END, values=(p[0], p[1], f"{p[4]:.2f}", p[5]))

    def adicionar_ao_carrinho(self):
        item = self.tree_prod.focus()
        if not item:
            return messagebox.showwarning("Seleção", "Selecione um produto.")
        try:
            qtd = int(self.entry_qtd.get())
        except ValueError:
            return messagebox.showerror("Erro", "Informe uma quantidade válida.")

        valores = self.tree_prod.item(item, 'values')
        id_prod = int(valores[0])
        nome = valores[1]
        preco = float(valores[2])
        estoque = int(valores[3])

        if qtd > estoque:
            return messagebox.showerror("Estoque insuficiente", f"Estoque disponível: {estoque}")

        self.carrinho.append((id_prod, nome, qtd, qtd * preco))
        self.tree_carrinho.insert("", tk.END, values=(id_prod, nome, qtd, f"{qtd * preco:.2f}"))
        self.atualizar_total()
        self.entry_qtd.delete(0, tk.END)

    def atualizar_total(self):
        total = sum(item[3] for item in self.carrinho)
        self.label_total.config(text=f"Total: R$ {total:.2f}")

    def cancelar(self):
        self.carrinho = []
        self.tree_carrinho.delete(*self.tree_carrinho.get_children())
        self.label_total.config(text="Total: R$ 0.00")
        self.entry_qtd.delete(0, tk.END)
        self.entry_cpf.delete(0, tk.END)
        self.label_nome_cliente.config(text="")
        self.cliente = None

    def finalizar(self):
        
        print("⚙️ Iniciando finalização da venda...")
        
        if not self.carrinho:
            return messagebox.showwarning("Carrinho vazio", "Nenhum item adicionado.")

        if not Caixa.caixa_em_aberto():
            return messagebox.showerror("Erro", "Nenhum caixa está aberto.")

        id_func = sessao.usuario_logado["id_func"]
        nome_func = sessao.usuario_logado["nome"]
        id_caixa = Caixa.caixa_em_aberto()
        total = sum(item[3] for item in self.carrinho)
        forma = self.forma_pagamento.get()
        id_cliente = self.cliente.cpf if self.cliente else None

        venda = Venda(forma_pagamento=forma, total=total, id_func=id_func, id_caixa=id_caixa, id_cliente=id_cliente)
        id_venda = venda.salvar()

        lista_itens = [(item[0], item[2], item[3] / item[2]) for item in self.carrinho]
        ItemVenda.salvar_em_lote(id_venda, lista_itens)

        for item in lista_itens:
            Estoque.remover(item[0], item[1])

        # Geração da nota fiscal em PDF
        itens_nf = []
        for item in lista_itens:
            id_produto, qtd, valor_unit = item
            nome_produto = next((p[1] for p in self.produtos if p[0] == id_produto), "Produto")
            itens_nf.append({
                "nome": nome_produto,
                "quantidade": qtd,
                "valor_unitario": valor_unit
            })

        funcionario_fake = type("Funcionario", (), {"nome": nome_func})()
        NotaFiscal.gerar_pdf(venda, itens_nf, cliente=self.cliente, funcionario=funcionario_fake)

        messagebox.showinfo("Venda concluída", f"Venda realizada com sucesso!\nID: {id_venda}")
        self.cancelar()
        self.carregar_produtos()

    def voltar_menu(self):
        self.destroy()
        TelaMenu().mainloop()
