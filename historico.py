historico_conversoes = [[]]

def mostrar_historico():
    print("---HISTÓRICO---")
    if len(historico_conversoes) > 1:
        for i in range(1,len(historico_conversoes)):
            print(f"{i}. | {historico_conversoes[i][0]} -> {historico_conversoes[i][1]} em {historico_conversoes[i][2]}")
    else:
        print("Histórico vazio!")