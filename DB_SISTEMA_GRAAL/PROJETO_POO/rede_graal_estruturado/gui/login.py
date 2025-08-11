import tkinter as tk
from tkinter import messagebox
from core.database import conectar
from core import sessao

class TelaLogin(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Login - Sistema Graal")
        self.state("zoomed")  # Tela cheia
        self.configure(bg="#f0f0f0")
        self._criar_interface()

    def _criar_interface(self):
        # Container central
        centro = tk.Frame(self, bg="#f0f0f0")
        centro.place(relx=0.5, rely=0.4, anchor="center")

        # Título
        tk.Label(centro, text="Login", font=("Arial", 18, "bold"), bg="#f0f0f0").grid(row=0, column=0, columnspan=2, pady=20)

        # Usuário
        tk.Label(centro, text="Usuário:", anchor="e", width=10, bg="#f0f0f0").grid(row=1, column=0, sticky="e", padx=5, pady=5)
        self.entry_login = tk.Entry(centro, width=30)
        self.entry_login.grid(row=1, column=1, pady=5)

        # Senha
        tk.Label(centro, text="Senha:", anchor="e", width=10, bg="#f0f0f0").grid(row=2, column=0, sticky="e", padx=5, pady=5)
        self.entry_senha = tk.Entry(centro, width=30, show="*")
        self.entry_senha.grid(row=2, column=1, pady=5)

        # Botão Entrar
        self.btn_login = tk.Button(centro, text="Entrar", width=15, command=self._autenticar)
        self.btn_login.grid(row=3, column=0, columnspan=2, pady=15)

        # Esqueci minha senha (não funcional)
        self.btn_esqueci = tk.Button(centro, text="Esqueci minha senha", relief="flat", fg="blue", bg="#f0f0f0", cursor="hand2")
        self.btn_esqueci.grid(row=4, column=0, columnspan=2)

    def _autenticar(self):
        login = self.entry_login.get().strip()
        senha = self.entry_senha.get().strip()

        if not login or not senha:
            return messagebox.showwarning("Atenção", "Preencha todos os campos.")

        try:
            conn = conectar()
            cursor = conn.cursor()
            cursor.execute("""
                SELECT id_func, nome FROM funcionario
                WHERE login = %s AND senha = %s
            """, (login, senha))
            resultado = cursor.fetchone()
            conn.close()

            if resultado:
                sessao.usuario_logado["id_func"] = resultado[0]
                sessao.usuario_logado["nome"] = resultado[1]
                messagebox.showinfo("Bem-vindo", f"Olá, {resultado[1]}!")

                self.destroy()

                # Só importa a tela do menu após o login ser bem-sucedido
                from gui.menu import TelaMenu
                TelaMenu().mainloop()
            else:
                messagebox.showerror("Erro", "Usuário ou senha inválidos.")
        except Exception as e:
            messagebox.showerror("Erro", f"Falha ao conectar:\n{e}")