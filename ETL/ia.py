import google.generativeai as genai
import os
from dotenv import load_dotenv


load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel('gemini-2.5-flash')
def gerar_usuario_fake():
    prompt = "Gere 1 primeiro nome brasileiro aleatório. Responda APENAS o nome, sem pontuação ou texto extra."
    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        print(f"Erro na IA: {e}")
        return "Usuario_Generico"

def gerar_destino_viagem(preferencia_clima):
    genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
    model = genai.GenerativeModel('gemini-2.5-flash')
    prompt = f"""
    Sugira APENAS O NOME de uma cidade/país ideal para viajar 
    para alguém que gosta de clima {preferencia_clima}.
    Sem explicações. Exemplo: "Paris, França"
    """
    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        print(f"Erro na IA: {e}")
        return "Destino Indisponível"

