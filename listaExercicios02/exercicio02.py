# 2) Uma escola técnica deseja informatizar o processo de análise de desempenho
# de uma turma ao final de um bimestre. Atualmente, os professores registram
# manualmente as notas dos alunos e calculam a média da turma, o que pode
# gerar erros e retrabalho.
# Para melhorar esse processo, foi solicitado o desenvolvimento de um programa
# em Python que auxilie o professor a:
# • Registrar o nome e a nota dos alunos
# • Calcular automaticamente a média da turma
# • Analisar o desempenho dos alunos em relação à média
# Desenvolver um programa em Python que utilize função para:
# • Coletar os dados de 5 alunos
# • Calcular a média da turma
# • Informar quantos alunos ficaram acima e abaixo da média

def analisar_turma():
    nomes = []
    notas = []
    
    for i in range(5):
        nomes.append(input(f"Nome do aluno {i+1}: "))
        notas.append(float(input(f"Nota do aluno {i+1}: ")))
    
    media = sum(notas) / 5
    acima = len([n for n in notas if n > media])
    abaixo = len([n for n in notas if n < media])
    
    print(f"\nMédia da Turma: {media:.2f}")
    print(f"Alunos acima da média: {acima}")
    print(f"Alunos abaixo da média: {abaixo}")

analisar_turma()