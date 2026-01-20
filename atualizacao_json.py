import json
import time
from database import conectar_banco
from ia import gerar_destino_viagem 

def adicionar_destinos():
    conn = conectar_banco()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT id, info FROM clientes")
        todos = cursor.fetchall()
        for linha in todos:
            id_cliente = linha[0]
            if isinstance(linha[1], str):
                dados = json.loads(linha[1])
            else:
                dados = linha[1]
            clima_do_cliente = dados.get("gosto_clima", "temperado") 
            sugestao_destino = gerar_destino_viagem(clima_do_cliente)
            dados["destino_sugerido"] = sugestao_destino
            novo_json = json.dumps(dados, ensure_ascii=False)
            cursor.execute("UPDATE clientes SET info = %s WHERE id = %s", (novo_json, id_cliente))
            conn.commit()
            time.sleep(4)
    except Exception as e:
        print(f"Deu erro: {e}")
    finally:
        cursor.close()
        conn.close()
