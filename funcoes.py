import tabulate

def adicionar_livro(listaLivros):
    titulo = input("Digite o título do livro: ").strip()
    autor = input("Digite o autor do livro: ").strip()
    livro = {
        "titulo": titulo,
        "autor": autor,
        "status": "disponível"
    }
    listaLivros.append(livro)
    print(f" Livro '{titulo}' adicionado com sucesso!\n")


def exibir_livros(listaLivros):
    if not listaLivros:
        print(" Nenhum livro cadastrado.")
        return
    
    tabela = [[livro["titulo"], livro["autor"], livro["status"]] for livro in listaLivros]
    print(" Lista de Livros:")
    print(tabulate(tabela, headers=["Título", "Autor", "Status"], tablefmt="grid"))
    print()


def emprestar_livro(listaLivros):
    titulo = input("Digite o título do livro que deseja emprestar: ").strip()
    for livro in listaLivros:
        if livro["titulo"].lower() == titulo.lower():
            if livro["status"] == "disponível":
                livro["status"] = "emprestado"
                print(f" O livro '{livro['titulo']}' foi emprestado com sucesso!")
                return
            else:
                print(" Este livro já está emprestado!")
                return
    print(" Livro não encontrado!")


def devolver_livro(listaLivros):
    titulo = input("Digite o título do livro que deseja devolver: ").strip()
    for livro in listaLivros:
        if livro["titulo"].lower() == titulo.lower():
            if livro["status"] == "emprestado":
                livro["status"] = "disponível"
                print(f" O livro '{livro['titulo']}' foi devolvido com sucesso!")
                return
            else:
                print(" Este livro já está disponível!")
                return
    print(" Livro não encontrado!")
