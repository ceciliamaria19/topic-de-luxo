class Passageiro:
    def __init__(self, nome: str, idade: int):
        self.nome = nome
        self.idade = idade

    def ePrioritario(self) -> bool:
        return self.idade >= 65

    def __str__(self):
        return f"{self.nome}:{self.idade}"
