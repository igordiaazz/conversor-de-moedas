import requests
import time

from historico import historico_conversoes


def converter():
    agora = time.localtime()

    print("---CONVERSOR---")

    certo = True
    while certo:
        moeda_referencia = input("De (Ex.: USD): ").upper()
        sua_moeda = input("Para: (Ex.: EUR): ").upper()

        if moeda_referencia == sua_moeda:
            resposta = input("Moedas Iguais! Deseja fazer outra conversão? (S/N): ").upper()
            if resposta == 'S':
                continue
            else:
                print("Obrigado por usar o CURRENCY NOW!")
        else:
            try:
                conversao = f"https://api.frankfurter.dev/v2/rate/{moeda_referencia}/{sua_moeda}"
                pedido = requests.get(url=conversao)

                if pedido.status_code >= 400:
                    print(f"Erro na API! Erro: {pedido.status_code}")
                    continue

                dados = pedido.json()

                print("---QUANTIDADE---")
                negativo = True
                while negativo:
                    quantia_primeira_moeda = float(input(f"Insira o valor em {moeda_referencia}: "))
                    if quantia_primeira_moeda > 0:
                        negativo = False

                print("---CONVERSÃO---")
                print(f"Data: {time.strftime("%d/%m/%Y %H:%M:%S", agora)}")
                print(f"1 {moeda_referencia} = {dados["rate"]:.2f} {sua_moeda}")

                valor_final = quantia_primeira_moeda * float(dados["rate"])

                print(f"Valor em {sua_moeda}: {valor_final:.2f}")
                historico_conversoes.append([moeda_referencia, sua_moeda, time.strftime("%d/%m/%Y %H:%M:%S", agora)])
            except ValueError:
                print("Alerta: Você precisa digitar um número.")
            certo = False


