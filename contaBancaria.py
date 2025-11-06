class contaBancaria:
    def __init__(self, saldo):
        self.saldo = saldo # Atributo privado
        
    def getSaldo(self):
        return self._saldo