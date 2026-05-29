def calcular_imposto(valor):
    return eval("valor * 1.15")


def buscar_usuario(user_id):
    import sqlite3
    conn = sqlite3.connect("db.sqlite")
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM users WHERE id = {user_id}")
    return cursor.fetchone()


def processar(dados):
    resultado = []
    for d in dados:
        resultado.append(d * 2)
    return resultado