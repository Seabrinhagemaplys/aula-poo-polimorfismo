from entrega import Entrega

class EnvioInternacional(Entrega):
    def __init__(self, distancia: float, peso: float, taxaDeImposto: float):
        super().__init__(distancia)
        if peso < 0:
            raise ValueError("Valor de peso inválido!")
        self.peso = peso
        if taxaDeImposto < 0:
            raise ValueError("Valor de taxa de imposto inválido!")
        self.taxaDeImposto = taxaDeImposto
    
    def calcular_frete(self):
        return (self.distancia* 2.0) + (self.peso * 3.0) + self.taxaDeImposto