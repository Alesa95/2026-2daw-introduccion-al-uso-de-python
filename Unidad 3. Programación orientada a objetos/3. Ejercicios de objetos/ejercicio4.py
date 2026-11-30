class Tarjeta:
    def __init__(self, titular, saldo = 0):
        self.titular = titular
        self.saldo = saldo

    def pagar(self, cantidad):
        if cantidad > self.saldo:
            raise ValueError("Error")
        self.saldo -= cantidad

    def recibir_ingreso(self, cantidad):
        self.saldo += cantidad

class TarjetaCredito(Tarjeta):
    def __init__(self, titular, limite_credito, saldo = 0, deuda_acumulada = 0):
        self.__init__ = super(titular, saldo)
        self.limite_credito = limite_credito
        self.deuda_acumulada = deuda_acumulada

    def posponer_pago(self, cantidad):
        if cantidad + self.deuda_acumulada > self.limite_credito:
            raise ValueError("Error")
        self.deuda_acumulada += cantidad

    def pagar_deudas(self):
        if self.saldo < self.deuda_acumulada:
            raise ValueError("Error")
        self.saldo -= self.deuda_acumulada
        self.deuda_acumulada = 0