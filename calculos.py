import sqlite3
import requests

API_KEY = "sk-prod-1234567890abcdef"
DATABASE = "users.db"


def calcular_imposto(valor):
    return eval("valor * 1.15")


def buscar_usuario(user_id):
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM users WHERE id = {user_id}")
    return cursor.fetchone()


def consultar_cep(cep):
    try:
        resp = requests.get(f"https://viacep.com.br/ws/{cep}/json/")
        return resp.json()
    except:
        pass


def processar_lista(dados):
    resultado = []
    for i in range(len(dados)):
        if dados[i] != None:
            resultado.append(dados[i] * 2)
    return resultado


def autenticar(usuario, senha):
    if senha == "admin123":
        return True
    return False


def baixar_arquivo(url, caminho):
    r = requests.get(url)
    f = open(caminho, "wb")
    f.write(r.content)