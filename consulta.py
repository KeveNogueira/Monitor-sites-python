from banco import conectar_e_Criar_table

conn = conectar_e_Criar_table()
cursor = conn.cursor()

print("----Ultimos 10 registros----")
for linha in cursor.execute(
    """
    SELECT id, data_hora, url, status_code, status_texto, tempo_ms
    FROM monitor
    ORDER BY id DESC
    LIMIT 10
 """):
    print(linha)

print("\n--- apenas falhas ou alertas (diferentes de 200)---")
for linha in cursor.execute(
    """
    SELECT data_hora, url, status_code, status_texto, tempo_ms
    FROM monitor
    WHERE status_code IS NULL OR status_code !=200
    ORDER BY id DESC
"""):
    print(linha)
conn.close()