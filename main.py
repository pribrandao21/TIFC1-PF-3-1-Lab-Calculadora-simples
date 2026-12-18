print("=== CALCULADORA ===")
print("1 - Adição")
print("2 - Subtração")
print("3 - Multiplicação")
print("4 - Divisão")

opcao = input("Escolha uma operação: ")

if opcao == "1":
    numero1 = float(input("Digite o primeiro número: "))
    numero2 = float(input("Digite o segundo número: "))
    print("Resultado:", numero1 + numero2)
elif opcao == "2":
    numero1 = float(input("Digite o primeiro número: "))
    numero2 = float(input("Digite o segundo número: "))
    print("Resultado:", numero1 - numero2)
elif opcao == "3":
    numero1 = float(input("Digite o primeiro número: "))
    numero2 = float(input("Digite o segundo número: "))
    print("Resultado:", numero1 * numero2)
elif opcao == "4":
    numero1 = float(input("Digite o primeiro número: "))
    numero2 = float(input("Digite o segundo número: "))
    if numero2 == 0:
            print("Não é possível dividir por zero.")
    else:
        print("Resultado:", numero1 / numero2)
else:
    print("Operação inválida.")

deseja_continuar = input("Deseja realizar outra operação? (s/n): ")
if deseja_continuar == "s":
    # Reiniciar a calculadora
    pass
else:
    print("Calculadora encerrada.")