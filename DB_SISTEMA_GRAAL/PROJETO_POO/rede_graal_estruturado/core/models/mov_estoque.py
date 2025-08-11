from core.database import conectar
from datetime import datetime

class MovimentacaoEstoque:
    @staticmethod
    def registrar(tipo, quantidade, id_produto):
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO mov_estoque (tipo, quantidade, data_hora, id_produto)
            VALUES (%s, %s, %s, %s)
        """, (tipo, quantidade, datetime.now(), id_produto))
        conn.commit()
        conn.close()

    @staticmethod
    def listar(id_produto, limite=10):
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT tipo, quantidade, data_hora
            FROM mov_estoque
            WHERE id_produto = %s
            ORDER BY data_hora DESC
            LIMIT %s
        """, (id_produto, limite))
        resultados = cursor.fetchall()
        conn.close()
        return resultados
