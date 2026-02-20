from datetime import datetime

class Transacao:
    def __init__(self, valor: float = 0.0, tipo: str = ""):
        self._valor = 0.0
        self.tipo = tipo
        self.data = datetime.now()
        self.valor = valor  # usa o setter

    @property
    def valor(self):
        return self._valor

    @valor.setter
    def valor(self, value):
        if value > 0:
            self._valor = value
        else:
            print("Erro: Valor Inválido")