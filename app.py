import os
import secrets
import string
from urllib.parse import urlparse

from dotenv import load_dotenv
from flask import Flask, jsonify, redirect, request
import pymysql

load_dotenv()

app = Flask(__name__)

MAX_URL_LENGTH = 2048


def conectar_banco():
    return pymysql.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "app_user"),
        password=os.getenv("SENHA_BANCO"),
        database=os.getenv("DB_NAME", "encurtador"),
        cursorclass=pymysql.cursors.DictCursor,
    )


def gerar_codigo_curto(tamanho: int = 6) -> str:
    caracteres = string.ascii_letters + string.digits
    return "".join(secrets.choice(caracteres) for _ in range(tamanho))


def validar_url_segura(url: str) -> bool:
    if not isinstance(url, str) or len(url) > MAX_URL_LENGTH:
        return False
    parsed = urlparse(url.strip())
    return parsed.scheme in ("http", "https") and bool(parsed.netloc)


@app.route("/encurtar", methods=["POST"])
def encurtar_url():
    dados = request.get_json(silent=True) or {}
    url_original = dados.get("url")

    if not url_original or not validar_url_segura(url_original):
        return jsonify({"erro": "URL inválida. Informe uma URL http:// ou https:// válida."}), 400

    url_original = url_original.strip()
    codigo_curto = gerar_codigo_curto()

    conexao = conectar_banco()
    try:
        with conexao.cursor() as cursor:
            sql = "INSERT INTO urls (url_original, codigo_curto) VALUES (%s, %s)"
            cursor.execute(sql, (url_original, codigo_curto))
        conexao.commit()
    finally:
        conexao.close()

    base_url = os.getenv("BASE_URL", "http://localhost:5000").rstrip("/")
    url_encurtada = f"{base_url}/{codigo_curto}"
    return jsonify({"url_original": url_original, "url_encurtada": url_encurtada}), 201


@app.route("/<codigo_curto>", methods=["GET"])
def redirecionar(codigo_curto):
    if not codigo_curto.isalnum() or len(codigo_curto) > 32:
        return jsonify({"erro": "Código inválido"}), 400

    conexao = conectar_banco()
    try:
        with conexao.cursor() as cursor:
            sql = "SELECT url_original FROM urls WHERE codigo_curto = %s"
            cursor.execute(sql, (codigo_curto,))
            resultado = cursor.fetchone()
    finally:
        conexao.close()

    if resultado and validar_url_segura(resultado["url_original"]):
        return redirect(resultado["url_original"])
    return jsonify({"erro": "URL não encontrada"}), 404


if __name__ == "__main__":
    debug_mode = os.getenv("FLASK_DEBUG", "false").lower() == "true"
    app.run(host="127.0.0.1", debug=debug_mode)
