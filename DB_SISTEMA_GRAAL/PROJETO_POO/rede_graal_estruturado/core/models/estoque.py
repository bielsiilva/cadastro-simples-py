from core.database import conectar
from datetime import datetime

class Estoque:
    @staticmethod
    def inicializar(id_produto):
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO estoque (id_produto, quantidade_atual) VALUES (%s, %s)", (id_produto, 0))
        conn.commit()
        conn.close()

    @staticmethod
    def ajustar(id_produto, tipo, quantidade):
        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("SELECT quantidade_atual FROM estoque WHERE id_produto = %s", (id_produto,))
        resultado = cursor.fetchone()

        if resultado:
            atual = resultado[0]
            nova = atual + quantidade if tipo == "entrada" else atual - quantidade
            if nova < 0:
                conn.close()
                return False
            cursor.execute("UPDATE estoque SET quantidade_atual = %s WHERE id_produto = %s", (nova, id_produto))
        else:
            if tipo == "saida":
                conn.close()
                return False
            cursor.execute("INSERT INTO estoque (id_produto, quantidade_atual) VALUES (%s, %s)", (id_produto, quantidade))

        cursor.execute("""
            INSERT INTO mov_estoque (tipo, quantidade, data_hora, id_produto)
            VALUES (%s, %s, %s, %s)
        """, (tipo, quantidade, datetime.now(), id_produto))

        conn.commit()
        conn.close()
        return True

    @staticmethod
    def adicionar(id_produto, quantidade):
        return Estoque.ajustar(id_produto, "entrada", quantidade)

    @staticmethod
    def remover(id_produto, quantidade):
        return Estoque.ajustar(id_produto, "saida", quantidade)
