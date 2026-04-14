# 1) Uma empresa de tecnologia está desenvolvendo um sistema de monitoramento
# ambiental para salas de servidores. Os sensores instalados nesses ambientes
# registram a temperatura em graus Celsius, porém o sistema de relatórios
# utilizado pela empresa trabalha com graus Fahrenheit.
# Para integrar os dois sistemas, foi solicitado o desenvolvimento de um programa
# em Python que realize essa conversão de forma automática.
# Criar um programa que utilize função para converter uma temperatura
# informada em Celsius (°C) para Fahrenheit (°F).

def converter(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit

temp = float(input("Temperatura em Celsius: "))
print(f"Relatório: {converter(temp)}°F")