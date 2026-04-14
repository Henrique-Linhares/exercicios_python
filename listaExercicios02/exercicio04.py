# 4) Uma loja de eletrônicos precisa controlar a entrada e saída de produtos em
# estoque. Para tornar o sistema mais organizado, cada ação será tratada por uma
# função diferente.
# Desenvolver um programa com mais de uma função para:
# • Registrar entrada de produtos
# • Registrar saída de produtos
# • Exibir o saldo atual em estoque
# Dados de Entrada
# • Quantidade inicial em estoque
# • Quantidade de entrada ou saída
# Funções Mínimas Esperadas
# • registrar_entrada(estoque, quantidade)
# • registrar_saida(estoque, quantidade)
# • exibir_estoque(estoque)
# Saída Esperada
# Quantidade atual de produtos no estoque após cada operação.

def registrar_entrada(estoque, quantidade):
    return estoque + quantidade

def registrar_saida(estoque, quantidade):
    if quantidade <= estoque:
        return estoque - quantidade
    else:
        print("Erro: Estoque insuficiente.")
        return estoque

def exibir_estoque(estoque):
    print(f"Saldo atual em estoque: {estoque} unidades.")

estoque_atual = int(input("Quantidade inicial: "))
estoque_atual = registrar_entrada(estoque_atual, 50)
exibir_estoque(estoque_atual)
estoque_atual = registrar_saida(estoque_atual, 20)
exibir_estoque(estoque_atual)