import csv
print("Programa que mostra a menor altura, maior altura e média das alturas do arquivo, da coluna B")

def valores_alturas(linhas):
    alturas = []
    for linha in linhas:
        linha = linha.strip()
        if not linha:
            continue

        dados = next(csv.reader([linha]))
        for valor in dados[1:2]:  
            try:
                alturas.append(float(valor.strip()))
            except (TypeError, ValueError):
                continue
    return alturas


def menor_altura(linhas):
    alturas = valores_alturas(linhas)
    metros = [altura / 39.37 for altura in alturas]
    return min(metros) if metros else None


def maior_altura(linhas):
    alturas = valores_alturas(linhas)
    metros = [altura / 39.37 for altura in alturas]
    return max(metros) if metros else None


def media_alturas(linhas):
    alturas = valores_alturas(linhas)
    metros = [altura / 39.37 for altura in alturas]
    return sum(metros) / len(metros) if metros else None


arquivo = open("hw_25000.csv", "r", encoding="utf-8")
linhas = arquivo.readlines()
arquivo.close()

print("Menor altura em metros:", menor_altura(linhas))
print("Maior altura em metros:", maior_altura(linhas))
print("Média das alturas em metros:", media_alturas(linhas))
