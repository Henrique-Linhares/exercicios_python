# 5) Uma empresa de transporte deseja criar um pequeno sistema para estimar o
# valor gasto com combustível em uma viagem. Antes de autorizar um percurso, o
# motorista informa alguns dados, e o sistema deve calcular se o valor total do
# combustível está dentro do orçamento permitido.
# Dados que o Sistema Deve Solicitar
# O programa deve solicitar ao usuário:
# • Distância do percurso (em quilômetros)
# • Consumo médio do veículo (km por litro)
# • Preço do combustível por litro (em reais)
# • Orçamento máximo disponível para a viagem (em reais)
# Regras de Cálculo
# 1. Calcule a quantidade de litros necessários:
# 2. litros = distância / consumo
# 3. Calcule o valor total do combustível:
# 4. valor_total = litros * preço_por_litro
# Regras de Decisão
# Após o cálculo, o sistema deve:
# • Se o valor total for menor ou igual ao orçamento, informar:
# Viagem autorizada.
# • Se o valor total for maior que o orçamento, informar:
# Viagem não autorizada. Orçamento insuficiente.

distancia = float(input("Distância (km): "))
consumo = float(input("Consumo médio (km/l): "))
preco = float(input("Preço do litro: R$ "))
orcamento = float(input("Orçamento máximo: R$ "))

litros_necessarios = distancia / consumo
valor_total = litros_necessarios * preco

if valor_total <= orcamento:
    print(f"Valor total: R$ {valor_total:.2f}. Viagem autorizada.")
else:
    print(f"Valor total: R$ {valor_total:.2f}. Viagem não autorizada. Orçamento insuficiente.")