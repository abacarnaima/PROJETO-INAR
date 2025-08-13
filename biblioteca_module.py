from autor import Autor
from livro import Livro


class Biblioteca:
    def __init__(self):
        self.livros = []
        self.autores = []
        self.next_livro_id = 1
        self.next_autor_id = 1

    # CRUD de Autor
    def adicionar_autor(self, nome, nacionalidade):
        autor = Autor(self.next_autor_id, nome, nacionalidade)
        self.autores.append(autor)
        self.next_autor_id += 1
        return autor

    def buscar_autor_por_id(self, autor_id):
        for autor in self.autores:
            if autor.id == autor_id:
                return autor
        return None

    # CRUD de Livro
    def criar_livro(self, titulo, ano, autor_id):
        autor = self.buscar_autor_por_id(autor_id)
        if autor:
            livro = Livro(self.next_livro_id, titulo, ano, autor)
            self.livros.append(livro)
            self.next_livro_id += 1
            print("Livro adicionado com sucesso!")
        else:
            print("Autor não encontrado.")

    def listar_livros(self):
        if not self.livros:
            print("Nenhum livro cadastrado.")
        for livro in self.livros:
            print(livro)

    def atualizar_livro(self, livro_id, novo_titulo=None, novo_ano=None, novo_autor_id=None):
        for livro in self.livros:
            if livro.id == livro_id:
                if novo_titulo:
                    livro.titulo = novo_titulo
                if novo_ano:
                    livro.ano = novo_ano
                if novo_autor_id:
                    novo_autor = self.buscar_autor_por_id(novo_autor_id)
                    if novo_autor:
                        livro.autor = novo_autor
                print("Livro atualizado com sucesso!")
                return
        print("Livro não encontrado.")

    def deletar_livro(self, livro_id):
        for livro in self.livros:
            if livro.id == livro_id:
                self.livros.remove(livro)
                print("Livro removido com sucesso!")
                return
        print("Livro não encontrado.")

