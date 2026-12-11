historico_conversoes = []

def mostrar_historico():
    print("---HISTÓRICO---")
    for i in range(0,len(historico_conversoes)):
        print(f"{i}. | {historico_conversoes[i][0]} -> {historico_conversoes[i][1]} | {historico_conversoes[i][2]}")