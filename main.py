import conversor
import historico

while True:
    print("---CURRENCY NOW!---")
    print("1. Conversor")
    print("2. Histórico")
    print("3. Sair")

    escolha = int(input("Insira um número: "))

    if escolha == 1:
        conversor.converter()
    elif escolha == 2:
        historico.mostrar_historico()
    elif escolha == 3:
        print("Finalizando...")
        break





