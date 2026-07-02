import csv
path_arquivo = "vendas.csv"

def ler_csv(nome_do_aquivo_csv: str) -> list[dict]:
    lista = []
    with open(nome_do_aquivo_csv, mode= "r", encoding='utf-8') as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            lista.append(linha)
    return lista

print(ler_csv(path_arquivo))