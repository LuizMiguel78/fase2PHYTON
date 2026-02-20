class ContaBancaria:
    def __init__(self, agencia: str, numero: str, saldo: float = 0.0):
        self.agencia = agencia
        self.numero = numero
        self._saldo = saldo  # atributo protegido

    @property
    def saldo(self):
        return self._saldo