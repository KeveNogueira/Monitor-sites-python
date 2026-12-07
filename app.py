lista = [10.0, 20.0, 30.0, 40.0, 50.0]

def somar(lista):
    total = 0
    for item in lista:
        total += item
    return total
print(somar(lista))

carrinho = [
    {"nome": "Caneta","preco": 2.5,"quantidade": 10},
    {"nome": "Caderno","preco": 15.0,"quantidade": 5},
    {"nome": "Lápis","preco": 1.0,"quantidade": 20}
]

def calcular_valor(carrinho):
    total = 0
    for item in carrinho:
        valor_total = item["preco"] * item["quantidade"]
        total += valor_total
        print(f"{item['nome']}: R${valor_total:.2f}")  
        
    return total

print(f"Valor total do carrinho: R${calcular_valor(carrinho):.2f}")



porta = [22,80,443]

def verificar_porta(porta):
    for i in porta:
        if i == 22:
            print(f"{i}: Porta SSH")
        elif i == 80:
            print(f"{i}: Porta HTTP")
        elif i == 443:
            print(f"{i}: Porta HTTPS")

    return porta

print(verificar_porta(porta))

servicos_por_portas = {
    22: "SSH",
    80: "HTTP",
    443: "HTTPS",
    8080: "HTTP alternativa / proxy"
}

portas= {22,80,443,8080}

for p in portas:
    servico = servicos_por_portas.get(p, "Porta desconhecida")
    print(f"{p}: {servico}")