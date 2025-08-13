from autor import Autor
class Livro:
    def __init__(self, id, titulo, ano, autor: Autor):
        self.id = id
        self.titulo = titulo
        self.ano = ano
        self.autor = autor

    def __str__(self):
        return f"{self.id}: '{self.titulo}' ({self.ano}), Autor: {self.autor}"
