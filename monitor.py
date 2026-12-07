from datetime import datetime
import requests
import time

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

        return f"{url}: | Status: {codigo} ({status_texto}) | Tempo: {tempo_ms} ms"

    except requests.exceptions.RequestException :
        return f"{url}: | ERRO: Falha na conexao"

with open("log_monitor.txt", "a", encoding = "utf-8") as arquivo:
    for site in sites:
        agora= datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        linha = f"{agora} - {verificar_sites(site)}\n"
        print(linha)
        arquivo.write(linha)
        