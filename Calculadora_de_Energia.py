preco_kWh = 0.5
consumo = float(input("especifique o valor: "))
total_de_consumo = consumo * preco_kWh
print("Calculadora de Energia")
print("1 - Total de consumo")
print("2 - Aplicar imposto de 15%")
print("3 - Adicionar desconto de 20%")
print("4 - Sair")
while True:
    opcao = int(input("escolha uma opção: "))
    if opcao == 1:
        print(total_de_consumo)
    elif opcao == 2:
        total_de_consumo *= 1.15
        print(total_de_consumo)
    elif opcao == 3:
        total_de_consumo *= 0.8
        print(total_de_consumo)
    elif opcao == 4:
        print(f"Total: R$ {total_de_consumo:.2f}")
        break
    else:
        print("opcão inválida")
        print(f"Total: R$ {total_de_consumo:.2f}")