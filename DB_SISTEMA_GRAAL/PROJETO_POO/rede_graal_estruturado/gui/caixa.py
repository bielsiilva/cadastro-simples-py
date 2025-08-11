import tkinter as tk
from tkinter import ttk, messagebox
from core.models.caixa import Caixa
from core import sessao
from gui.base import TelaBase
from gui.menu import TelaMenu

class TelaCaixa(TelaBase):
    def __init__(self):
        super().__init__("Controle de Caixa")
        self.state("zoomed")
        self._criar_interface()
        self.carregar_caixas()

    def _criar_interface(self):
        container = tk.Frame(self, bg="#f4f4f4")
        container.pack(expand=True, fill=tk.BOTH, padx=20, pady=20)

        frame_abertura = tk.Frame(container, pady=10, bg="#f4f4f4")
        frame_abertura.pack()

        tk.Label(frame_abertura, text="Valor de Abertura:").pack(side=tk.LEFT)
        self.entry_valor_abertura = tk.Entry(frame_abertura, width=10)
        self.entry_valor_abertura.pack(side=tk.LEFT, padx=5)
        tk.Button(frame_abertura, text="Abrir Caixa", bg="green", fg="white", command=self.abrir_caixa).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_abertura, text="Fechar Caixa", bg="red", fg="white", command=self.fechar_caixa).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_abertura, text="Voltar ao Menu", command=self.voltar_menu).pack(side=tk.LEFT, padx=5)

        self.label_status = tk.Label(container, text="", font=("Arial", 12), bg="#f4f4f4")
        self.label_status.pack(pady=10)

        colunas = ("ID", "Abertura", "Valor Abertura", "Total Vendas", "Fechamento", "Valor Fechamento", "Funcionário")
        self.tree = ttk.Treeview(container, columns=colunas, show="headings", height=15)
        for col in colunas:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)
        self.tree.pack(pady=10, expand=True)

    def carregar_caixas(self):
        self.tree.delete(*self.tree.get_children())
        caixas = Caixa.listar_todos()
        for caixa in caixas:
            id_caixa = caixa[0]
            data_abertura = caixa[1].strftime("%d/%m/%Y %H:%M")
            valor_abertura = f"R$ {caixa[2]:.2f}"
            valor_fechamento = f"R$ {caixa[3]:.2f}" if caixa[3] is not None else "---"
            nome_funcionario = caixa[4]
            total_vendas = f"R$ {caixa[5]:.2f}" if caixa[5] is not None else "R$ 0.00"
            data_fechamento = caixa[6].strftime("%d/%m/%Y %H:%M") if caixa[6] else "---"

            self.tree.insert("", tk.END, values=(
                id_caixa,
                data_abertura,
                valor_abertura,
                total_vendas,
                data_fechamento,
                valor_fechamento,
                nome_funcionario
            ))

        if Caixa.caixa_em_aberto():
            self.label_status.config(text="✅ Há um caixa em aberto.", fg="green")
        else:
            self.label_status.config(text="❌ Nenhum caixa em aberto.", fg="red")

    def abrir_caixa(self):
        if Caixa.caixa_em_aberto():
            return messagebox.showwarning("Aviso", "Já existe um caixa em aberto.")

        try:
            valor = float(self.entry_valor_abertura.get())
        except ValueError:
            return messagebox.showerror("Erro", "Informe um valor válido.")

        caixa = Caixa(valor_abertura=valor, id_func_abertura=sessao.usuario_logado["id_func"])
        caixa.abrir()
        messagebox.showinfo("Caixa", "Caixa aberto com sucesso!")
        self.entry_valor_abertura.delete(0, tk.END)
        self.carregar_caixas()

    def fechar_caixa(self):
        id_caixa = Caixa.caixa_em_aberto()
        if not id_caixa:
            return messagebox.showwarning("Aviso", "Nenhum caixa em aberto.")

        caixa = Caixa(id_caixa=id_caixa)
        caixa.fechar()
        messagebox.showinfo("Caixa", "Caixa fechado com sucesso!")
        self.carregar_caixas()

    def voltar_menu(self):
        self.destroy()
        TelaMenu().mainloop()
