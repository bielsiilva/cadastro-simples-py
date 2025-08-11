ConnectionRefusedError

import mysql.connector

def conectar():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Eita.biel3",
        database="rede_graal"
    )
