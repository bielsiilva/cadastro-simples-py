import os
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from core.database import conectar

class NotaFiscal:
    @staticmethod
    def gerar_pdf(venda, itens, cliente=None, funcionario=None):
        os.makedirs("notas_fiscais", exist_ok=True)

        caminho = os.path.join("notas_fiscais", f"NF_{venda.id_venda}.pdf")
        c = canvas.Canvas(caminho, pagesize=A4)
        largura, altura = A4

        y = altura - 50
        c.setFont("Helvetica-Bold", 14)
        c.drawString(50, y, "Nota Fiscal - Rede Graal")

        y -= 30
        c.setFont("Helvetica", 10)
        c.drawString(50, y, f"ID Venda: {venda.id_venda}")
        c.drawString(200, y, f"Data: {venda.data_hora.strftime('%d/%m/%Y %H:%M')}")

        y -= 20
        if cliente:
            c.drawString(50, y, f"Cliente: {cliente.nome}")
            c.drawString(300, y, f"CPF: {cliente.cpf}")
            y -= 20
        else:
            c.drawString(50, y, "Cliente: --- (não informado)")
            y -= 20

        if funcionario:
            c.drawString(50, y, f"Vendedor: {funcionario.nome}")
            y -= 20

        c.drawString(50, y, f"Forma de Pagamento: {venda.forma_pagamento.capitalize()}")
        y -= 30

        c.setFont("Helvetica-Bold", 10)
        c.drawString(50, y, "Itens:")
        y -= 20

        c.setFont("Helvetica", 10)
        c.drawString(50, y, "Produto")
        c.drawString(250, y, "Qtd")
        c.drawString(300, y, "Valor Unit.")
        c.drawString(400, y, "Subtotal")
        y -= 15
        c.line(50, y, 500, y)
        y -= 15

        total = 0
        for item in itens:
            nome = item["nome"]
            qtd = item["quantidade"]
            valor_unit = item["valor_unitario"]
            subtotal = qtd * valor_unit
            total += subtotal

            c.drawString(50, y, nome)
            c.drawString(250, y, str(qtd))
            c.drawString(300, y, f"R$ {valor_unit:.2f}")
            c.drawString(400, y, f"R$ {subtotal:.2f}")
            y -= 20
            if y < 100:
                c.showPage()
                y = altura - 50

        y -= 10
        c.line(50, y, 500, y)
        y -= 25
        c.setFont("Helvetica-Bold", 12)
        c.drawString(50, y, f"TOTAL: R$ {total:.2f}")

        c.save()

        # ✅ Registrar a nota na tabela nota_fiscal
        conn = conectar()
        cursor = conn.cursor()

        # 👇 Debug opcional
        print("Salvando nota fiscal no banco com os seguintes dados:")
        print("Data:", venda.data_hora)
        print("Total:", total)
        print("ID Venda:", venda.id_venda)
        print("CPF:", cliente.cpf if cliente else None)

        cursor.execute("SELECT id_nota FROM nota_fiscal WHERE id_venda = %s", (venda.id_venda,))
        existe = cursor.fetchone()

        if not existe:
            cursor.execute("""
                INSERT INTO nota_fiscal (data_emissao, valor_total, id_venda, cliente_cpf)
                VALUES (%s, %s, %s, %s)
            """, (
                venda.data_hora,
                total,
                venda.id_venda,
                cliente.cpf if cliente else None
            ))
            conn.commit()
        conn.close()

        return caminho

    @staticmethod
    def listar():
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT nf.id_venda, nf.data_emissao, nf.valor_total, nf.cliente_cpf, c.nome
            FROM nota_fiscal nf
            LEFT JOIN cliente c ON nf.cliente_cpf = c.cpf
            ORDER BY nf.data_emissao DESC
        """)
        resultados = cursor.fetchall()
        conn.close()
        return resultados
