class Autor:
    def __init__(self, id, nome, nacionalidade):
        self.id = id
        self.nome = nome
        self.nacionalidade = nacionalidade

    def __str__(self):
        return f"{self.nome} ({self.nacionalidade})"
