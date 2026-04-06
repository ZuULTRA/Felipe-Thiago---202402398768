import pandas as pd

# PARTE 1
df = pd.read_csv("livros.csv", sep=";")

print("\nPrimeiras linhas:")
print(df.head())

print("\nInformações:")
print(df.info())


print("\nEstatísticas:")
print(df.describe())

print("\nValores nulos:")
print(df.isnull().sum())

livros_zero = df[df["paginas"] == 0]
print("\nLivros com 0 páginas:")
print(livros_zero)
print("Quantidade:", len(livros_zero))

print("\nLivros por ano:")
print(df["ano"].value_counts().sort_index())

# PARTE 2 

df["faixa_paginas"] = df["paginas"].apply(
    lambda x: "Curto" if x < 150 else ("Médio" if x <= 350 else "Longo")
)

df_limpo = df[df["paginas"] > 0].copy()

removidos = len(df) - len(df_limpo)
print("\nRegistros removidos:", removidos)

mediana_ano = df_limpo["ano"].median()
df_limpo["ano"] = df_limpo["ano"].fillna(mediana_ano).astype(int)

df_limpo["decada"] = (df_limpo["ano"] // 10) * 10

print("\nLivros por década:")
print(df_limpo["decada"].value_counts().sort_index())
