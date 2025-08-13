from biblioteca_module import Biblioteca

print("Executando menu...")
def menu_biblioteca():
    print("Executando menu...")
    biblioteca = Biblioteca()

    while True:
        print("\n===== MENU BIBLIOTECA =====")
        print("1. Adicionar Autor")
        print("2. Criar Livro")
        print("3. Listar Livros")
        print("4. Atualizar Livro")
        print("5. Deletar Livro")
        print("0. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Nome do autor: ")
            nacionalidade = input("Nacionalidade do autor: ")
            autor = biblioteca.adicionar_autor(nome, nacionalidade)
            print(f"Autor adicionado: {autor.nome} (ID: {autor.id})")

        elif opcao == "2":
            titulo = input("Título do livro: ")
            ano = input("Ano de publicação: ")
            try:
                autor_id = int(input("ID do autor: "))
                biblioteca.criar_livro(titulo, ano, autor_id)
            except ValueError:
                print("ID do autor deve ser um número.")

        elif opcao == "3":
            biblioteca.listar_livros()

        elif opcao == "4":
            try:
                livro_id = int(input("ID do livro a ser atualizado: "))
                novo_titulo = input("Novo título (pressione Enter para manter o atual): ")
                novo_ano = input("Novo ano (pressione Enter para manter o atual): ")
                novo_autor_id_input = input("Novo ID do autor (pressione Enter para manter o atual): ")

                novo_autor_id = int(novo_autor_id_input) if novo_autor_id_input else None
                biblioteca.atualizar_livro(
                    livro_id,
                    novo_titulo if novo_titulo else None,
                    novo_ano if novo_ano else None,
                    novo_autor_id
                )
            except ValueError:
                print("ID inválido.")

        elif opcao == "5":
            try:
                livro_id = int(input("ID do livro a ser deletado: "))
                biblioteca.deletar_livro(livro_id)
            except ValueError:
                print("ID inválido.")

        elif opcao == "0":
            print("Saindo do programa...")
            break

        else:
            print("Opção inválida. Tente novamente.")



menu_biblioteca()
