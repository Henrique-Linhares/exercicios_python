# 7) Uma empresa industrial deseja informatizar a avaliação mensal de desempenho
# de seus funcionários. Essa avaliação considera produtividade, qualidade e
# assiduidade, gerando uma classificação final que será utilizada pelo setor de
# Recursos Humanos para promoções e bonificações.
# O programa deve solicitar:
# 1. Nome do funcionário
# 2. Quantidade de tarefas concluídas no mês
# 3. Quantidade de erros registrados nas tarefas
# 4. Quantidade de faltas no mês
# Regras de Avaliação
# Produtividade
# • Alta → 50 tarefas ou mais
#
# • Média → de 30 a 49 tarefas
# • Baixa → menos de 30 tarefas
# Qualidade
# • Excelente → até 2 erros
# • Boa → de 3 a 5 erros
# • Ruim → mais de 5 erros
# Assiduidade
# • Boa → até 1 falta
# • Regular → 2 ou 3 faltas
# • Ruim → mais de 3 faltas
# Classificação Final
# O funcionário será classificado como:
# • Destaque
# ✓ Produtividade Alta
# ✓ Qualidade Excelente ou Boa
# ✓ Assiduidade Boa
# • Adequado
# ✓ Atende pelo menos dois critérios positivos
# • Insatisfatório
# ✓ Caso contrário

nome = input("Nome do funcionário: ")
tarefas = int(input("Tarefas concluídas: "))
erros = int(input("Erros registrados: "))
faltas = int(input("Faltas no mês: "))

produtividade_alta = tarefas >= 50
qualidade_boa_excedente = erros <= 5
assiduidade_boa = faltas <= 1

criterios_positivos = 0
if tarefas >= 30: criterios_positivos += 1
if erros <= 5: criterios_positivos += 1
if faltas <= 3: criterios_positivos += 1

if tarefas >= 50 and erros <= 2 and faltas <= 1:
    print(f"Funcionário {nome}: Classificação DESTAQUE")
elif criterios_positivos >= 2:
    print(f"Funcionário {nome}: Classificação ADEQUADO")
else:
    print(f"Funcionário {nome}: Classificação INSATISFATÓRIO")
