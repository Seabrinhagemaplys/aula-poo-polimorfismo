from envioexpresso import EnvioExpresso
from enviosimples import EnvioSimples
from enviointernacional import EnvioInternacional
from entrega import Entrega


EntregaSimples = EnvioSimples(47)
EntregaExpressa = EnvioExpresso(59, 31)
EntregaInternacional = EnvioInternacional(28, 39, 10)

listaEntregas: list[Entrega] = [EntregaSimples, EntregaExpressa, EntregaInternacional] 

for entrega in listaEntregas:
    print(f"O frete dessa entrega é de R${entrega.calcular_frete()}.")
