# Monitor de Sites com Python e SQLite

Script em Python para monitoramento automatizado de disponibilidade e tempo de resposta (HTTP) de URLs, com persistência de histórico em banco de dados **SQLite** e registro em arquivo de log.

## Funcionalidades

- Verificação de status HTTP (`200 OK`, erros `4xx`, falhas `5xx` e erros de conexão/timeout).
- Medição do tempo de resposta em milissegundos (`ms`).
- Armazenamento estruturado e persistente em banco de dados local (`monitor.db`).
- Registro sincronizado em arquivo de texto (`log_monitor.txt`).
- Script dedicado para consulta de registros recentes e filtragem de falhas via SQL (`SELECT`).

## Estrutura do Projeto

- `banco.py`: Módulo responsável pela conexão com o SQLite, criação da tabela `monitor` e inserção dos logs.
- `monitor.py`: Script principal que realiza as requisições HTTP, mede a latência e grava os resultados no banco e no `.txt`.
- `consulta.py`: Script de consulta SQL para visualizar os últimos registros e filtrar ocorrências com falha ou alerta.

## Tecnologias Utilizadas

- **Python 3**
- **Requests** (requisições HTTP)
- **SQLite3** (banco de dados relacional embutido)

## Como Executar

1. Clone o repositório e acesse a pasta do projeto:
   ```bash
   git clone [https://github.com/KeveNogueira/Monitor-sites-python.git](https://github.com/KeveNogueira/Monitor-sites-python.git)
   cd Monitor-sites-python

   1. Instale as dependencias necessárias:

      pip install requests

   2. Execute o monitoramento:

      python monitor.py
   
   3. Consulte os dados salvos no banco:

      python consulta.py

   
