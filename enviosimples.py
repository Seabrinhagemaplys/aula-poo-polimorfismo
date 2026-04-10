from entrega import Entrega

class EnvioSimples(Entrega):
    def __init__(self, distancia: float):
        super().__init__(distancia)
    
    def calcular_frete(self):
        return 1.0 * self.distancia