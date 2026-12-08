from datetime import datetime
import requests
import time
from banco import conectar_e_Criar_table, inserir_log   

sites = [
    "https://www.google.com",
    "https://httpbin.org/status/404",
    "https://httpbin.org/status/500",
    "http://dominio-inexistente.com"
]

def verificar_sites(url):
    try: 
        inicio = time.time()
        respostas = requests.get(url, timeout=5)
        tempo_ms= round((time.time() - inicio) * 1000, 1)
        codigo = respostas.status_code

        if codigo == 200:
            status_texto= "OK"
        elif codigo >= 400 and codigo <500:
            status_texto = "Alerta/Cliente"
        elif codigo >=500:
            status_texto = "Falha no servidor"
        else:
            status_texto =  "Outros"

        return codigo, status_texto, tempo_ms

    except requests.exceptions.RequestException :
        return None, "Falha na requisição", None
    
conn = conectar_e_Criar_table()

try:
  with open("log_monitor.txt", "a", encoding = "utf-8") as arquivo:
    for site in sites:
        agora= datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        codigo, status_texto, tempo_ms = verificar_sites(site)

        #1. Salvarno banco sqlite
        inserir_log(conn, site, codigo, status_texto, tempo_ms, data_hora= agora)

        #2. Formata para o terminal e para o arquivo .txt
        if codigo is not None:
            linha = f"{agora} - {site}: | Status: {codigo} ({status_texto}) | Tempo: {tempo_ms} ms\n"
        else:
            linha = f"{agora} - {site}: | ERRO: { status_texto}\n"

        
        print(linha.strip())
        arquivo.write(linha)

finally:
    conn.close()