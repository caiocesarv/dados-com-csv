import csv
import pandas as pd

with open("vendas.csv", newline="", encoding="utf-8") as arquivo:
    leitor = csv.reader(arquivo)
    for linha in leitor:
        print(linha)
        
#lendo com pandas
ler_com_pandas=pd.read_csv("vendas.csv")
print(ler_com_pandas)
#exibir as primeiras 5 linhas
cincolinhas = ler_com_pandas.head()
print(cincolinhas)
#exibir as últimas 5 linhas
ultimas_cinco = ler_com_pandas.tail(5)
print(ultimas_cinco)
# Exibir todo o DataFrame
print("== DataFrame Completo ==")
print(ler_com_pandas, "\n")

# Exibir as primeiras 5 linhas
print("== Primeiras 5 linhas ==")
print(ler_com_pandas.head(5), "\n")

# Exibir as últimas 5 linhas
print("== Últimas 5 linhas ==")
print(ler_com_pandas.tail(5), "\n")

# Quantidade de linhas e colunas
print("== Dimensão da Tabela ==")
print(ler_com_pandas.shape, "\n")

# Nome das colunas
print("== Nomes das Colunas ==")
print(ler_com_pandas.columns, "\n")

# Tipos de dados
print("== Tipos de Dados ==")
print(ler_com_pandas.dtypes, "\n")

# Informações do DataFrame
print("== Informações do DataFrame ==")
print(ler_com_pandas.info(), "\n")

# Estatísticas descritivas
print("== Estatísticas descritivas ==")
print(ler_com_pandas.describe(), "\n")

# Produtos únicos
print("== Produtos únicos ==")
print(ler_com_pandas["Produto"].unique(), "\n")

# Quantidade de produtos diferentes
print("== Quantidade de produtos diferentes ==")
print(ler_com_pandas["Produto"].nunique(), "\n")

# Contagem de cada produto
print("== Contagem de cada produto ==")
print(ler_com_pandas["Produto"].value_counts(), "\n")

# Soma de todas as quantidades
print("== Soma das Quantidades ==")
print(ler_com_pandas["Quantidade"].sum(), "\n")

# Média das quantidades
print("== Média das Quantidades ==")
print(ler_com_pandas["Quantidade"].mean(), "\n")

# Valor máximo da quantidade
print("== Quantidade Máxima ==")
print(ler_com_pandas["Quantidade"].max(), "\n")

# Valor mínimo da quantidade
print("== Quantidade Mínima ==")
print(ler_com_pandas["Quantidade"].min(), "\n")

# Ordenar pela quantidade (maior para menor)
print("== Ordenado pela Quantidade (descendente) ==")
print(ler_com_pandas.sort_values("Quantidade", ascending=False), "\n")

