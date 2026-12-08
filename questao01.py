import def_potencia

print("Programa que solicita um numero e calcula o triplo do quadrado e subtraia 3 unidades")

base = float(input("Digite um numero: "))
etapa = def_potencia.potencia(base, 2)
resultado = etapa -3
print(f"O resultado é {resultado}")