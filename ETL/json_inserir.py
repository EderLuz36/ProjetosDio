import json
import random
from ia import gerar_usuario_fake
from database import conectar_banco

def rodar_injecao():
    conn = conectar_banco()
    cursor = conn.cursor()
    tabela_sql = """
    CREATE TABLE IF NOT EXISTS clientes (
        id INT AUTO_INCREMENT PRIMARY KEY,
        info JSON
    );
    """
    cursor.execute(tabela_sql)
    quantidade_gerar = input("Quantos clientes deseja gerar e salvar no banco? ")
    if not quantidade_gerar.isdigit():
        print("Por favor, digite um número válido.")
        return
    for i in range(int(quantidade_gerar)):
        clima = random.choice(["frio", "temperado", "quente"])
        nome_ia = gerar_usuario_fake()
        cliente = {
            "nome": nome_ia,
            "gosto_clima": clima
        }
        json_para_banco = json.dumps(cliente, ensure_ascii=False)
        sql = "INSERT INTO clientes (info) VALUES (%s)"
        cursor.execute(sql, (json_para_banco,))
    conn.commit()
    cursor.close()
    conn.close()



            





