from abc import abstractmethod, ABC
import math

class CuerpoGeometrico(ABC):
    @abstractmethod
    def superficie(self):
        pass

    @abstractmethod
    def volumen(self):
        pass

class Cubo(CuerpoGeometrico):
    def __init__(self, lado : int = 1):
        self.lado = lado

    def superficie(self):
        return self.lado * self.lado * 6

    def volumen(self):
        return self.lado ** 3

    def __str__(self):
        return f"Cubo(Lado={self.lado})"

class Cilindro(CuerpoGeometrico):
    def __init__(self, radio : int = 1, altura : int = 1):
        self.radio = radio
        self.altura = altura

    def superficie(self):
        return (2 * math.pi * self.radio * self.altura) + (2 * math.pi * self.radio**2)

    def volumen(self):
        return math.pi * self.radio**2 * self.altura

    def __str__(self):
        return f"Cilindro(Radio={self.radio}, Altura={self.altura})"