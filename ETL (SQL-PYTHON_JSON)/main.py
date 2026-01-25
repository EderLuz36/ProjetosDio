from atualizacao_json import adicionar_destinos
from json_inserir import rodar_injecao
import os


menu = """
Escolha uma opção:
1. Gerar e inserir clientes no banco
2. Adicionar destinos sugeridos aos clientes
3. Sair
"""
def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')
while True:
    escolha = input(menu)
    if escolha == '1':
        limpar_tela()
        rodar_injecao()
    elif escolha == '2':
        limpar_tela()
        adicionar_destinos()
    elif escolha == '3':
        print("Saindo...")
        break
    else:
        print("Opção inválida.")
