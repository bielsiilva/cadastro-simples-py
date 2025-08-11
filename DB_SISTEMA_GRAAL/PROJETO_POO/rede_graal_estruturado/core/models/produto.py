from core.database import conectar

class Produto:
    def __init__(self, id_produto, nome, codigo_barra, categoria, preco_unitario):
        self.id_produto = id_produto
        self.nome = nome
        self.codigo_barra = codigo_barra
        self.categoria = categoria
        self.preco_unitario = preco_unitario

    def salvar(self):
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO produto (nome, codigo_barra, categoria, preco_unitario)
            VALUES (%s, %s, %s, %s)
        """, (self.nome, self.codigo_barra, self.categoria, self.preco_unitario))
        conn.commit()
        self.id_produto = cursor.lastrowid
        conn.close()
        return self.id_produto

    def atualizar(self):
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE produto
            SET nome=%s, codigo_barra=%s, categoria=%s, preco_unitario=%s
            WHERE id_produto=%s
        """, (self.nome, self.codigo_barra, self.categoria, self.preco_unitario, self.id_produto))
        conn.commit()
        conn.close()

    @staticmethod
    def excluir(id_produto):
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM mov_estoque WHERE id_produto = %s", (id_produto,))
        cursor.execute("DELETE FROM estoque WHERE id_produto = %s", (id_produto,))
        cursor.execute("DELETE FROM produto WHERE id_produto = %s", (id_produto,))
        conn.commit()
        conn.close()

    @staticmethod
    def listar_com_estoque():
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT p.id_produto, p.nome, p.codigo_barra, p.categoria, p.preco_unitario,
                   IFNULL(e.quantidade_atual, 0)
            FROM produto p
            LEFT JOIN estoque e ON p.id_produto = e.id_produto
        """)
        produtos = cursor.fetchall()
        conn.close()
        return produtos

    @staticmethod
    def buscar_com_estoque(filtro):
        conn = conectar()
        cursor = conn.cursor()
        termo = f"%{filtro}%"
        cursor.execute("""
            SELECT p.id_produto, p.nome, p.codigo_barra, p.categoria, p.preco_unitario,
                   IFNULL(e.quantidade_atual, 0)
            FROM produto p
            LEFT JOIN estoque e ON p.id_produto = e.id_produto
            WHERE p.nome LIKE %s OR p.codigo_barra LIKE %s
        """, (termo, termo))
        produtos = cursor.fetchall()
        conn.close()
        return produtos
