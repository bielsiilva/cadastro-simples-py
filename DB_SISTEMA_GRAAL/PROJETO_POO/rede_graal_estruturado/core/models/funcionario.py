from core.database import conectar

class Funcionario:
    def __init__(self, id_func, nome, login, senha):
        self.id_func = id_func
        self.nome = nome
        self.login = login
        self.senha = senha

    def salvar(self):
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO funcionario (nome, login, senha)
            VALUES (%s, %s, %s)
        """, (self.nome, self.login, self.senha))
        conn.commit()
        conn.close()

    def atualizar(self):
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE funcionario
            SET nome = %s, login = %s, senha = %s
            WHERE id_func = %s
        """, (self.nome, self.login, self.senha, self.id_func))
        conn.commit()
        conn.close()

    @staticmethod
    def excluir(id_func):
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM funcionario WHERE id_func = %s", (id_func,))
        conn.commit()
        conn.close()

    @staticmethod
    def listar():
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT id_func, nome, login FROM funcionario ORDER BY nome")
        funcionarios = []
        for row in cursor.fetchall():
            funcionarios.append(Funcionario(*row, None))  # senha como None
        conn.close()
        return funcionarios

    @staticmethod
    def buscar_por_login(login):
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM funcionario WHERE login = %s", (login,))
        resultado = cursor.fetchone()
        conn.close()
        return resultado
