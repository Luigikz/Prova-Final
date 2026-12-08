import math

print("Programa que calcula o valor final da compra do cliente")

vc = float(input("Informe o valor da compra em reais: "))
fp = input("Informe a forma de pagamento: ")
av = int(input("Parcelado em quantas vezes?: "))

if fp == "Cartão" and av == "1":
    desconto = vc * 0.05
    valor_final = vc - desconto
    print(f"O valor final da compra é: R${valor_final:.2f}")

if fp == "Pix" or fp == "Dinheiro" and av == "1":
    desconto = vc * 0.10
    valor_final = vc - desconto
    print(f"O valor final da compra é: R${valor_final:.2f}")

if av == 3:
    print(f"Sem alteração no valor, preço final é de:{vc}")

if av >= 4:
    acrescimo = vc * 0.15
    valor_final = vc + acrescimo
print(f"O valr final da compra é: R${valor_final}")