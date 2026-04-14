# 2) Uma empresa deseja automatizar a verificação de horas extras dos seus
# colaboradores.
# De acordo com as regras da empresa, a jornada normal de trabalho diária é de
# 8 horas. Caso o funcionário trabalhe mais do que esse período, o sistema deve
# identificar que houve hora extra.
# O programa deve solicitar ao usuário:
# • Quantidade de horas trabalhadas no dia
# Regra de Negócio
# • Se o funcionário trabalhou mais de 8 horas → houve hora extra
# • Caso contrário → não houve hora extra

horas = float(input("Quantidade de horas trabalhadas no dia: "))

if horas > 8:
    print("Houve hora extra")
else:
    print("Não houve hora extra")