from core.database import conectar
from datetime import datetime

class Caixa:
    def __init__(self, id_caixa=None, data_abertura=None, valor_abertura=0.0, data_fechamento=None, valor_fechamento=None, id_func_abertura=None):
        self.id_caixa = id_caixa
        self.data_abertura = data_abertura
        self.valor_abertura = valor_abertura
        self.data_fechamento = data_fechamento
        self.valor_fechamento = valor_fechamento
        self.id_func_abertura = id_func_abertura

    def abrir(self):
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO caixa (data_abertura, valor_abertura, id_func_abertura)
            VALUES (%s, %s, %s)
        """, (datetime.now(), self.valor_abertura, self.id_func_abertura))
        conn.commit()
        self.id_caixa = cursor.lastrowid
        conn.close()
        return self.id_caixa

    def fechar(self):
        conn = conectar()
        cursor = conn.cursor()

        # Garantir que o caixa exista
        cursor.execute("SELECT valor_abertura FROM caixa WHERE id_caixa = %s", (self.id_caixa,))
        resultado = cursor.fetchone()
        if not resultado:
            conn.close()
            return

        self.valor_abertura = resultado[0]

        # Buscar total de vendas — se não houver, considerar 0.0
        cursor.execute("SELECT SUM(total) FROM venda WHERE id_caixa = %s", (self.id_caixa,))
        total_vendas = cursor.fetchone()[0] or 0.0

        self.valor_fechamento = self.valor_abertura + total_vendas

        # Atualizar fechamento
        cursor.execute("""
            UPDATE caixa
            SET data_fechamento = %s, valor_fechamento = %s
            WHERE id_caixa = %s
        """, (datetime.now(), self.valor_fechamento, self.id_caixa))

        conn.commit()
        conn.close()

    @staticmethod
    def caixa_em_aberto():
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id_caixa FROM caixa WHERE data_fechamento IS NULL
            ORDER BY data_abertura DESC LIMIT 1
        """)
        resultado = cursor.fetchone()
        conn.close()
        return resultado[0] if resultado else None

    @staticmethod
    def listar_todos():
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT c.id_caixa, c.data_abertura, c.valor_abertura,
                   c.valor_fechamento, f.nome,
                   (SELECT SUM(v.total) FROM venda v WHERE v.id_caixa = c.id_caixa) as total_vendas,
                   c.data_fechamento
            FROM caixa c
            JOIN funcionario f ON c.id_func_abertura = f.id_func
            ORDER BY c.data_abertura DESC
        """)
        caixas = cursor.fetchall()
        conn.close()
        return caixas
