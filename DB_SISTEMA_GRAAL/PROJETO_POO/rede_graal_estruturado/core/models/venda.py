from core.database import conectar
from datetime import datetime

class Venda:
    def __init__(self, id_venda=None, data_hora=None, total=0.0,
                 forma_pagamento="dinheiro", id_caixa=None, id_func=None,
                 id_cliente=None):
        self.id_venda = id_venda
        self.data_hora = data_hora or datetime.now()
        self.total = total
        self.forma_pagamento = forma_pagamento
        self.id_caixa = id_caixa
        self.id_func = id_func
        self.id_cliente = id_cliente

    def salvar(self):
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO venda (data_hora, total, forma_pagamento, id_caixa, id_func, id_cliente)
            VALUES (NOW(), %s, %s, %s, %s, %s)
        """, (
            self.total,
            self.forma_pagamento,
            self.id_caixa,
            self.id_func,
            self.id_cliente
        ))
        conn.commit()
        self.id_venda = cursor.lastrowid

        # 🔧 Buscar a data da venda do banco
        cursor.execute("SELECT data_hora FROM venda WHERE id_venda = %s", (self.id_venda,))
        self.data_hora = cursor.fetchone()[0]

        conn.close()
        return self.id_venda


    @staticmethod
    def listar_por_data(data_inicio, data_fim):
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id_venda, data_hora, total, forma_pagamento, id_caixa, id_func, id_cliente
            FROM venda
            WHERE data_hora BETWEEN %s AND %s
            ORDER BY data_hora DESC
        """, (data_inicio, data_fim))
        resultado = cursor.fetchall()
        conn.close()
        return resultado

    @staticmethod
    def buscar(id_venda):
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM venda WHERE id_venda = %s", (id_venda,))
        row = cursor.fetchone()
        conn.close()
        return Venda(*row) if row else None

    @staticmethod
    def excluir(id_venda):
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM item_venda WHERE id_venda = %s", (id_venda,))
        cursor.execute("DELETE FROM venda WHERE id_venda = %s", (id_venda,))
        conn.commit()
        conn.close()
