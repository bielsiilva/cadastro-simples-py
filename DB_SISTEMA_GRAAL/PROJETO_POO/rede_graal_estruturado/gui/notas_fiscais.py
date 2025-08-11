import tkinter as tk
from tkinter import ttk, messagebox
import os
import webbrowser
from gui.base import TelaBase
from gui.menu import TelaMenu
from core.models.nota_fiscal import NotaFiscal

class TelaNotasFiscais(TelaBase):
    def __init__(self):
        super().__init__("Histórico de Notas Fiscais")
        self.state("zoomed")
        self._criar_interface()
        self.carregar_notas()

    def _criar_interface(self):
        container = tk.Frame(self, bg="#f4f4f4")
        container.pack(expand=True, fill=tk.BOTH, padx=20, pady=20)

        # Título
        tk.Label(container, text="Notas Fiscais Emitidas", font=("Arial", 16, "bold"), bg="#f4f4f4").pack(pady=10)

        # Tabela
        colunas = ("ID", "Data", "Valor", "CPF Cliente", "Nome Cliente")
        self.tree = ttk.Treeview(container, columns=colunas, show="headings", height=15)
        for col in colunas:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=180)
        self.tree.pack(pady=10)

        # Botões
        botoes_frame = tk.Frame(container, bg="#f4f4f4")
        botoes_frame.pack(pady=10)

        tk.Button(botoes_frame, text="Abrir Nota Fiscal Selecionada", command=self.abrir_pdf, bg="blue", fg="white", width=25).pack(side=tk.LEFT, padx=5)
        tk.Button(botoes_frame, text="Voltar ao Menu", command=self.voltar_menu, width=20).pack(side=tk.LEFT, padx=5)

    def carregar_notas(self):
        self.tree.delete(*self.tree.get_children())
        notas = NotaFiscal.listar()
        for n in notas:
            self.tree.insert("", tk.END, values=n)

    def abrir_pdf(self):
        item = self.tree.focus()
        if not item:
            return messagebox.showwarning("Atenção", "Selecione uma nota fiscal.")
        id_venda = self.tree.item(item, 'values')[0]
        caminho_relativo = os.path.join("notas_fiscais", f"NF_{id_venda}.pdf")
        caminho_absoluto = os.path.abspath(caminho_relativo)

        if os.path.exists(caminho_absoluto):
            webbrowser.open(f"file:///{caminho_absoluto}")
        else:
            messagebox.showerror("Erro", f"O arquivo {caminho_relativo} não foi encontrado.")

    def voltar_menu(self):
        self.destroy()
        TelaMenu().mainloop()
