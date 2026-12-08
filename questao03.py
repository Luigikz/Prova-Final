print("Programa que solicita 12 números, armazena em lista, mostra em ordem cresente e mostra os 10 do meio ")
valores = []
for i in range(12):
    valor = float(input(f"Digite o {i+1}º número: "))
    valores.append(valor)

for valor in valores:
    print(valor)
print(valores[1:11])