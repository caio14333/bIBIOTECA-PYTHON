from funcoes import adicionar_livro, exibir_livros, emprestar_livro, devolver_livro

def main():
    listaLivros = []

    while True:
        print("""
========= MENU =========
1 - Adicionar livro
2 - Exibir todos os livros
3 - Emprestar livro
4 - Devolver livro
0 - Sair
========================
""")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            adicionar_livro(listaLivros)
        elif opcao == "2":
            exibir_livros(listaLivros)
        elif opcao == "3":
            emprestar_livro(listaLivros)
        elif opcao == "4":
            devolver_livro(listaLivros)
        elif opcao == "0":
            print(" Encerrando o programa. Até mais!\n")
            break
        else:
            print(" Opção inválida! Tente novamente.\n")

main()
