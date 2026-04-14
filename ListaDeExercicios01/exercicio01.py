# 1) Leia a idade de uma pessoa e classifique como:
# • Criança (0 a 12)
# • Adolescente (13 a 17)
# • Adulto (18 a 59)
# • Idoso (60 ou mais)

idade = int(input("Digite a idade: "))

if idade <= 12:
    print("Você é uma criança")
elif idade <= 17:
    print("você é um adolescente")
elif idade <= 59:
    print("você é um adulto")
else:
    print("Você é um idoso")