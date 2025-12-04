from src.passageiro import Passageiro

class Topic:
    def __init__(self, capacidade: int, qtdPrioritarios: int):
        if qtdPrioritarios > capacidade:
            raise ValueError("Quantidade de assentos prioritários não pode ser maior que a capacidade total")

        self.capacidade = capacidade
        self.assentosPrioritarios = [None] * qtdPrioritarios
        self.assentosNormais = [None] * (capacidade - qtdPrioritarios)

    def getAssentosPrioritarios(self):
        return self.assentosPrioritarios

    def getAssentosNormais(self):
        return self.assentosNormais

    def getVagas(self) -> int:
        return self.assentosPrioritarios.count(None) + self.assentosNormais.count(None)

    def subir(self, passageiro: Passageiro) -> bool:
        # Caso o passageiro seja prioritário
        if passageiro.ePrioritario():
            # tenta primeiro prioridade
            for i in range(len(self.assentosPrioritarios)):
                if self.assentosPrioritarios[i] is None:
                    self.assentosPrioritarios[i] = passageiro
                    return True

            # depois os normais
            for i in range(len(self.assentosNormais)):
                if self.assentosNormais[i] is None:
                    self.assentosNormais[i] = passageiro
                    return True

        else:
            # Passageiro NÃO prioritário
            # tenta normal
            for i in range(len(self.assentosNormais)):
                if self.assentosNormais[i] is None:
                    self.assentosNormais[i] = passageiro
                    return True

            # se não der, tenta prioritário
            for i in range(len(self.assentosPrioritarios)):
                if self.assentosPrioritarios[i] is None:
                    self.assentosPrioritarios[i] = passageiro
                    return True

        return False

    def descer(self, nome: str) -> bool:
        # preferenciais
        for i in range(len(self.assentosPrioritarios)):
            p = self.assentosPrioritarios[i]
            if p is not None and p.nome == nome:
                self.assentosPrioritarios[i] = None
                return True

        # normais
        for i in range(len(self.assentosNormais)):
            p = self.assentosNormais[i]
            if p is not None and p.nome == nome:
                self.assentosNormais[i] = None
                return True

        return False

    def __str__(self):
        result = "["

        for a in self.assentosPrioritarios:
            result += f" @{a}" if a else " @"

        for a in self.assentosNormais:
            result += f" ={a}" if a else " ="

        result += " ]"
        return result
