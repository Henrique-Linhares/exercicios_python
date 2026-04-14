# 4) Uma loja de departamentos está implantando um sistema simples de vendas
# para calcular automaticamente o desconto aplicado ao cliente, de acordo com o
# valor total da compra.
# O caixa informa o valor da compra, e o sistema deve identificar qual percentual
# de desconto será aplicado, exibindo também o valor final a pagar.
# O programa deve solicitar ao usuário:
# • Valor total da compra (em reais)
# Regras de Desconto
# O sistema deve aplicar os seguintes critérios:
# • Compras de até R$ 100,00 → Não possuem desconto
#
# • Compras acima de R$ 100,00 e até R$ 300,00 → Desconto de 10%
# • Compras acima de R$ 300,00 → Desconto de 20%
# Regras de Decisão
# Após identificar a faixa de valor:
# 1. Calcule o valor do desconto.
# 2. Calcule o valor final da compra.
# 3. Exiba todas as informações para o cliente.

valor_compra = float(input("Valor total da compra: R$ "))

if valor_compra <= 100:
    desconto = 0
elif valor_compra <= 300:
    desconto = 0.10
else:
    desconto = 0.20

valor_desconto = valor_compra * desconto
valor_final = valor_compra - valor_desconto

print(f"Valor do desconto: R$ {valor_desconto:.2f}")
print(f"Valor final a pagar: R$ {valor_final:.2f}")