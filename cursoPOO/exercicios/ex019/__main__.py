from crud import *

"""
Estrutura:


cadastro.db

pessoas -> cod (INTEGER) / nome (TEXT) / altura (REAL)
"""


def exibirMenu():
    print(f"""
{"="*30}
      SISTEMA DE CADASTRO
{"="*30}
1 - Cadastrar pessoa
2 - Listar pessoas
3 - Atualizar pessoa
4 - Excluir pessoa
5 - Buscar por nome
0 - Sair
{"="*30}
    """)


def main():

    if not criarBanco():
        print("Erro na conexão com o banco")
        raise SystemExit

    while True:
        exibirMenu()
        escolha = input("Escolha uma opção: ").strip()

        match(escolha):
            case "1":
                nome = input("Insira o nome: ").strip()
                altura = float(input("Insira a altura: "))
                if cadastrar_pessoa(nome, altura):
                    print("Pessoa cadastrada com sucesso")                
                else:
                    print("\nNão foi possível cadastrar a pessoa")
            case "2":
                if not listar_pessoas():
                    print("\nNão foi possível listar as pessoas")
            case "3":
                if not atualizar_pessoa():
                    print("\nNão foi possível atualizar a pessoa")
            case "4":
                if not excluir_pessoa():
                    print("\nNão foi possível excluir a pessoa")
            case "5":
                nome = input("Insira o nome: ").strip()
                if not buscar_por_nome(nome):
                    print("\nNão foi possível buscar a pessoa pelo nome")
            case "0":
                print("\nSaindo...")
                break
            case _:
                print("\nEscolha inválida")

        input("\nPressione uma tecla para continuar ")

if __name__ == "__main__":
    main()