import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os
import sys
from core import sessao

def caminho_icone(nome_arquivo):
    if getattr(sys, 'frozen', False):
        # Para .exe via PyInstaller
        return os.path.join(sys._MEIPASS, "assets", "icons", nome_arquivo)
    return os.path.join("assets", "icons", nome_arquivo)

class TelaMenu(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Menu Principal - Sistema Graal")
        self.state("zoomed")
        self.configure(bg="#f4f4f4")

        self._criar_interface()

    def _criar_interface(self):
        tk.Label(self, text=f"Bem-vindo, {sessao.usuario_logado['nome']}!", font=("Arial", 16), bg="#f4f4f4").pack(pady=20)

        container = tk.Frame(self, bg="#f4f4f4")
        container.pack(expand=True)

        botoes = [
            ("Caixa", "caixa.png", lambda: self.abrir_tela("caixa")),
            ("Vendas", "vendas.png", lambda: self.abrir_tela("vendas")),
            ("Clientes", "clientes.png", lambda: self.abrir_tela("clientes")),
            ("Funcionários", "funcionarios.png", lambda: self.abrir_tela("funcionarios")),
            ("Produtos", "produtos.png", lambda: self.abrir_tela("produtos")),
            ("Notas Fiscais", "notafiscal.png", lambda: self.abrir_tela("notas_fiscais")),
            ("Sair", "sair.png", self.sair),
        ]

        linha = tk.Frame(container, bg="#f4f4f4")
        linha.pack()

        self.icones = {}

        for i, (texto, img, comando) in enumerate(botoes):
            if i > 0 and i % 4 == 0:
                linha = tk.Frame(container, bg="#f4f4f4")
                linha.pack(pady=10)

            caminho_img = caminho_icone(img)
            if os.path.exists(caminho_img):
                imagem = Image.open(caminho_img).resize((64, 64))
                icon = ImageTk.PhotoImage(imagem)
                self.icones[img] = icon
                btn = tk.Button(linha, text=texto, image=icon, compound="top", command=comando, width=100, height=100)
            else:
                btn = tk.Button(linha, text=texto, command=comando, width=15, height=5)

            btn.pack(side=tk.LEFT, padx=10)

    def abrir_tela(self, nome):
        self.destroy()

        # Importações locais para evitar circular import
        if nome == "caixa":
            from gui.caixa import TelaCaixa
            TelaCaixa().mainloop()
        elif nome == "vendas":
            from gui.vendas import TelaVendas
            TelaVendas().mainloop()
        elif nome == "clientes":
            from gui.clientes import TelaClientes
            TelaClientes().mainloop()
        elif nome == "funcionarios":
            from gui.funcionarios import TelaFuncionarios
            TelaFuncionarios().mainloop()
        elif nome == "produtos":
            from gui.produtos import TelaProdutos
            TelaProdutos().mainloop()
        elif nome == "notas_fiscais":
            from gui.notas_fiscais import TelaNotasFiscais
            TelaNotasFiscais().mainloop()

    def sair(self):
        if messagebox.askyesno("Sair", "Deseja encerrar o sistema?"):
            self.destroy()
