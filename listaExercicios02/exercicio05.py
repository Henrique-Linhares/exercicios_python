# 5) Um banco digital está desenvolvendo um sistema simples de atendimento ao
# cliente, no qual cada operação (consulta de saldo, saque e depósito) deve ser
# tratada de forma modular para facilitar a expansão futura do sistema.

# Desenvolver um programa que utilize múltiplas funções para:
# • Exibir o menu de opções
# • Consultar saldo
# • Realizar saque
# • Realizar depósito
# Dados de Entrada
# • Opção escolhida pelo usuário
# • Valores para saque ou depósito
# Funções Mínimas Esperadas
# • exibir_menu()
# • consultar_saldo(saldo)
# • realizar_saque(saldo, valor)
# • realizar_deposito(saldo, valor)
# Saída Esperada
# Saldo atualizado após cada operação.

def exibir_menu():
    print("\n--- BANCO DIGITAL ---")
    print("1. Consultar Saldo")
    print("2. Saque")
    print("3. Depósito")
    print("4. Sair")

def consultar_saldo(saldo):
    print(f"Seu saldo atual: R$ {saldo:.2f}")

def realizar_saque(saldo, valor):
    if valor <= saldo:
        print("Saque realizado com sucesso!")
        return saldo - valor
    else:
        print("Saldo insuficiente.")
        return saldo

def realizar_deposito(saldo, valor):
    print("Depósito realizado com sucesso!")
    return saldo + valor

saldo = 1000.00
while True:
    exibir_menu()
    opcao = input("Escolha uma opção: ")
    
    if opcao == '1':
        consultar_saldo(saldo)
    elif opcao == '2':
        v = float(input("Valor do saque: "))
        saldo = realizar_saque(saldo, v)
    elif opcao == '3':
        v = float(input("Valor do depósito: "))
        saldo = realizar_deposito(saldo, v)
    elif opcao == '4':
        print("Saindo...")
        break
    else:
        print("Opção inválida.")