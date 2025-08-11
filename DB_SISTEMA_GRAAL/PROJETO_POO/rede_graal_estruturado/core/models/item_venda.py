from core.database import conectar

class ItemVenda:
    def __init__(self, id_item=None, id_venda=None, id_produto=None,
                 quantidade=0, preco_unitario=0.0):
        self.id_item = id_item
        self.id_venda = id_venda
        self.id_produto = id_produto
        self.quantidade = quantidade
        self.preco_unitario = preco_unitario

    @staticmethod
    def salvar_em_lote(id_venda, lista_itens):
        """
        lista_itens: lista de tuplas (id_produto, quantidade, preco_unitario)
        """
        conn = conectar()
        cursor = conn.cursor()
        for prod_id, qtd, preco in lista_itens:
            cursor.execute("""
                INSERT INTO item_venda
                (id_venda, id_produto, quantidade, preco_unitario)
                VALUES (%s, %s, %s, %s)
            """, (id_venda, prod_id, qtd, preco))
        conn.commit()
        conn.close()

    @staticmethod
    def listar_por_venda(id_venda):
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT iv.id_item, iv.id_produto, p.nome, iv.quantidade, iv.preco_unitario
            FROM item_venda iv
            JOIN produto p ON p.id_produto = iv.id_produto
            WHERE iv.id_venda = %s
        """, (id_venda,))
        rows = cursor.fetchall()
        conn.close()
        return rows
