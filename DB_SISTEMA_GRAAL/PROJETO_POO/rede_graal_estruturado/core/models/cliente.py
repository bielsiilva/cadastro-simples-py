from core.database import conectar

class Cliente:
    def __init__(self, cpf, nome, telefone, email):
        self.cpf = cpf
        self.nome = nome
        self.telefone = telefone
        self.email = email

    def salvar(self):
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO cliente (cpf, nome, telefone, email)
            VALUES (%s, %s, %s, %s)
        """, (self.cpf, self.nome, self.telefone, self.email))
        conn.commit()
        conn.close()

    def atualizar(self):
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE cliente
            SET nome = %s, telefone = %s, email = %s
            WHERE cpf = %s
        """, (self.nome, self.telefone, self.email, self.cpf))
        conn.commit()
        conn.close()

    @staticmethod
    def excluir(cpf):
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM cliente WHERE cpf = %s", (cpf,))
        conn.commit()
        conn.close()

    @staticmethod
    def listar():
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT cpf, nome, telefone, email FROM cliente")
        clientes = cursor.fetchall()
        conn.close()
        return [Cliente(*dados) for dados in clientes]

    @staticmethod
    def buscar(cpf):
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT cpf, nome, telefone, email FROM cliente WHERE cpf = %s", (cpf,))
        dados = cursor.fetchone()
        conn.close()
        return Cliente(*dados) if dados else None
