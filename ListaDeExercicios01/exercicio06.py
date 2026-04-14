# 6) Uma escola deseja informatizar o controle de acesso à biblioteca. Para entrar na
# biblioteca, o aluno precisa atender a regras específicas, de acordo com sua idade
# e situação acadêmica.
# Regras do Sistema
# • O aluno deve informar:
# ✓ Seu nome
# ✓ Sua idade
# ✓ Sua situação acadêmica, que pode ser:
# ▪ regular
# ▪ irregular
#
# • O acesso à biblioteca será definido da seguinte forma:
# ✓ Alunos com idade menor que 12 anos não podem entrar sozinhos,
# independentemente da situação acadêmica.
# ✓ Alunos com idade entre 12 e 17 anos:
# ▪ Situação regular → acesso permitido
# ▪ Situação irregular → acesso negado
# ✓ Alunos com 18 anos ou mais têm acesso permitido,
# independentemente da situação acadêmica.

nome = input("Nome do aluno: ")
idade = int(input("Idade: "))
situacao = input("Situação (regular/irregular): ").lower()

if idade < 12:
    print("Acesso negado: Alunos menores de 12 anos não podem entrar sozinhos")
elif 12 <= idade <= 17:
    if situacao == "regular":
        print("Acesso permitido")
    else:
        print("Acesso negado: Situação acadêmica irregular")
else:
    print("Acesso permitido")