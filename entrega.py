from abc import ABC, abstractmethod

class Entrega(ABC):
    def __init__(self, distancia: float):
        if distancia < 0:
            raise ValueError("Valor Inválido")
        self.distancia = distancia

    @abstractmethod
    def calcular_frete(self):
        pass