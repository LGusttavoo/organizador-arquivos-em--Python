import os
import shutil


def criar_diretorio_se_nao_existir(caminho):
    if not os.path.exists(caminho):
        os.makedirs(caminho)


def organizar_arquivos(diretorio):
    if not os.path.isdir(diretorio):
        print("❌ Diretório não encontrado.")
        return

    arquivos = os.listdir(diretorio)

    if not arquivos:
        print("⚠️ O diretório está vazio.")
        return

    for arquivo in arquivos:
        caminho_arquivo = os.path.join(diretorio, arquivo)

        if os.path.isfile(caminho_arquivo):

            if "." not in arquivo:
                continue

            extensao = arquivo.split('.')[-1].lower()
            pasta_destino = os.path.join(diretorio, extensao)

            criar_diretorio_se_nao_existir(pasta_destino)

            caminho_destino = os.path.join(pasta_destino, arquivo)

            try:
                shutil.move(caminho_arquivo, caminho_destino)
                print(f"✅ {arquivo} movido para pasta '{extensao}'")
            except Exception as e:
                print(f"❌ Erro ao mover {arquivo}: {e}")


def mostrar_menu():
    print("\n===== ORGANIZADOR DE ARQUIVOS =====")
    print("1 - Organizar arquivos")
    print("2 - Sair")


def main():
    while True:
        mostrar_menu()
        escolha = input("Escolha uma opção: ")

        if escolha == "1":
            diretorio = input("Digite o caminho do diretório: ")
            organizar_arquivos(diretorio)

        elif escolha == "2":
            print("Encerrando programa...")
            break

        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()