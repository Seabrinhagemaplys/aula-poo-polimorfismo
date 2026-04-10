from entrega import Entrega

class EnvioExpresso(Entrega):
    def __init__(self, distancia: float, peso: float):
        super().__init__(distancia)
        if peso < 0:
            raise ValueError("Valor de peso inválido!")
        self.peso = peso

    def calcular_frete(self):
        return self.distancia * 1.5 * self.peso * 2.0