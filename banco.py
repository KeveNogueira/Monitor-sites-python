import sqlite3
from datetime import datetime

def conectar_e_Criar_table(nome_banco="monitor.db"):
    conexao = sqlite3.connect(nome_banco)
    cursor = conexao.cursor()

    cursor.execute ("""
    CREATE TABLE IF NOT EXISTS monitor (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    data_hora TEXT NOT NULL,
    url TEXT NOT NULL,
    status_code INTEGER,
    status_texto TEXT NOT NULL,
    tempo_ms REAL
    )
    """)

    conexao.commit()
    return conexao

def inserir_log(conexao, url, status_code, status_texto, tempo_ms, data_hora=None):
    if data_hora is None:
        data_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        cursor = conexao.cursor()
        cursor.execute("""
        INSERT INTO monitor (data_hora, url, status_code, status_texto, tempo_ms)
        VALUES(?,?,?,?,?)
        """,
        (data_hora, url, status_code, status_texto, tempo_ms),
        )
        conexao.commit()        

if __name__ == "__main__":
    conn = conectar_e_Criar_table()
    inserir_log(conn, "https://exemplo.com", 200, "OK", 128.4)
    inserir_log(conn, "https://fora-do-ar.com", None, "Not Found", None)

    cursor= conn.cursor()
    for linha in cursor.execute("SELECT id, data_hora, url, status_code, status_texto, tempo_ms FROM monitor"):
        print(linha)
    conn.close()