from flask import Flask, request, redirect, jsonify
import pymysql
import random
import string
import os
from dotenv import load_dotenv


load_dotenv() 

app = Flask(__name__)

def conectar_banco():
    return pymysql.connect(
        host='localhost',
        user='app_user',
        password=os.getenv('SENHA_BANCO'),
        database='encurtador',
        cursorclass=pymysql.cursors.DictCursor
)

def gerar_codigo_curto(tamanho=6):
    caracteres = string.ascii_letters + string.digits
    return ''.join(random.choice(caracteres) for _ in range(tamanho))

@app.route('/encurtar', methods=['POST'])
def encurtar_url():
    dados = request.get_json()
    url_original= dados.get('url')

    if not url_original:
        return jsonify({"erro": "Nenhuma URL fornecida"}), 400

    codigo_curto = gerar_codigo_curto()
    conexao = conectar_banco()
    cursor = conexao.cursor()
    sql = "INSERT INTO urls (url_original, codigo_curto) VALUES (%s, %s)"
    cursor.execute(sql,(url_original, codigo_curto))
    conexao.commit()
    conexao.close()


    url_encurtada = f"http://localhost:5000/{codigo_curto}"
    return jsonify({"url_original": url_original, "url_encurtada": url_encurtada}), 201

@app.route('/<codigo_curto>', methods=['GET'])
def redirecionar(codigo_curto):
    conexao = conectar_banco()
    cursor = conexao.cursor()
    sql = "SELECT url_original FROM  urls WHERE codigo_curto =%s"
    cursor.execute(sql, (codigo_curto,))
    resultado = cursor.fetchone()
    conexao.close()


    if resultado:
        return redirect(resultado['url_original'])
    else:
        return jsonify({"erro": "URL não encontrada"}),404
    

if __name__ =='__main__':
    app.run(debug=True)