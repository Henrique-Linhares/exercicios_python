# 3) Uma plataforma de streaming de filmes e séries está implementando um novo
# recurso de controle parental, cujo objetivo é garantir que cada usuário tenha
# acesso apenas aos conteúdos adequados à sua faixa etária.
# Para isso, o sistema precisa analisar a idade informada no cadastro do usuário
# e, com base nas regras de classificação indicativa, determinar quais tipos de
# conteúdo ele está autorizado a assistir.
# A equipe de desenvolvimento foi encarregada de criar um módulo em Python
# responsável por realizar essa verificação de forma automática e padronizada.

# Desenvolver um programa em Python que utilize função para:
# • Receber a idade e nome do usuário
# • Determinar e retornar a classificação etária permitida para acesso aos
# conteúdos da plataforma
# Regras de Classificação
# A função deve seguir as regras abaixo:
# • Idade menor que 10 anos → Conteúdo Livre
# • Idade entre 10 e 13 anos → Classificação 10+
# • Idade entre 14 e 17 anos → Classificação 14+
# • Idade igual ou superior a 18 anos → Classificação 18+

def verificar_classificacao(nome, idade):
    if idade < 10:
        return "Conteúdo Livre"
    elif idade <= 13:
        return "Classificação 10+"
    elif idade <= 17:
        return "Classificação 14+"
    else:
        return "Classificação 18+"

nome = input("Nome do usuário: ")
idade = int(input("Idade: "))
print(f"Usuário {nome}: Acesso autorizado para {verificar_classificacao(nome, idade)}")