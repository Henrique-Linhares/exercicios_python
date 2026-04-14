# 3) Desenvolva um programa que solicite ao usuário três valores inteiros.
# Após a leitura dos dados, o programa deve exibir os valores em ordem crescente,
# independentemente da ordem em que foram informados.

n1 = int(input("Digite o primeiro valor: "))
n2 = int(input("Digite o segundo valor: "))
n3 = int(input("Digite o terceiro valor: "))

valores = [n1, n2, n3]
valores.sort()

print(f"Valores em ordem crescente: {valores}")