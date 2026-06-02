# 🔗 Encurtador de URLs em Python

Um projeto back-end de encurtamento de URLs construído do zero para praticar a criação de APIs RESTful, manipulação de rotas e integração segura com banco de dados relacional.

## 🚀 Tecnologias Utilizadas
* **Linguagem:** Python
* **Framework:** Flask
* **Banco de Dados:** MariaDB / MySQL
* **Testes de API:** cURL (Terminal) e Postman

## ⚙️ Funcionalidades
* Recebimento de URLs longas via método `POST`.
* Geração de hashes/códigos curtos únicos para redirecionamento.
* Armazenamento e persistência de dados utilizando a biblioteca `pymysql`.
* Redirecionamento HTTP automatizado (Status 302) via método `GET`.

## 🛡️ Foco em Segurança e Boas Práticas
* Separação de privilégios no Banco de Dados: A aplicação não utiliza o usuário `root`, e sim um usuário com permissões restritas (apenas `GRANT ALL` na tabela específica), aplicando conceitos fundamentais de Hardening.
* Isolamento de ambiente de desenvolvimento utilizando `venv`.

## 💻 Como Rodar o Projeto Localmente

1. Clone este repositório:
   ```Bash
   git clone [https://github.com/llkerSobrinho/encurtador-url.git](https://github.com/llkerSobrinho/encurtador-url.git)
   
   ``` 

   
2. Crie e ative o ambiente virtual:
    ```Bash

    python3 -m venv venv
    source venv/bin/activate
    ```
3.  Instale as dependências:
    ```Bash

    pip install -r requirements.txt
    ```
4. Configure o MariaDB com o banco e usuário necessários (instruções completas não incluídas por segurança, modifique a string de conexão no app.py).

5. Inicie o servidor:
    ```Bash

    python app.py
    
    ```