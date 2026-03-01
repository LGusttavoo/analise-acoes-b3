import pandas as pd
import sqlite3

# -----------------------------------------------
# CARREGANDO OS DADOS DO BANCO DE DADOS
# -----------------------------------------------

# Conectamos ao banco que criamos na Etapa 2
conexao = sqlite3.connect("acoes.db")

# Carregamos os dados direto do banco para um DataFrame
# Aqui já usamos SQL para buscar os dados!
dados = pd.read_sql("SELECT * FROM cotacoes", conexao)

conexao.close()

print("✅ Dados carregados do banco com sucesso!")
print(f"Total de registros: {len(dados)}\n")

# -----------------------------------------------
# ANÁLISE 1 - VARIAÇÃO PERCENTUAL DIÁRIA
# -----------------------------------------------

# Calculamos o quanto o preço variou em % a cada dia
# Fazemos isso separado por ticker com o groupby
dados["variacao_pct"] = dados.groupby("ticker")["fechamento"].pct_change() * 100

# Arredondamos para 2 casas decimais
dados["variacao_pct"] = dados["variacao_pct"].round(2)

print("--- Variação percentual diária (primeiras linhas) ---")
print(dados[["data", "ticker", "fechamento", "variacao_pct"]].head(10))

# -----------------------------------------------
# ANÁLISE 2 - MÉDIA MÓVEL DE 20 DIAS
# -----------------------------------------------

# A média móvel suaviza as variações e mostra a tendência do preço
# É muito usada em análise financeira
dados["media_movel_20"] = (
    dados.groupby("ticker")["fechamento"]
    .transform(lambda x: x.rolling(window=20).mean())
    .round(2)
)

print("\n--- Média móvel de 20 dias (primeiras linhas com valor) ---")
print(dados[["data", "ticker", "fechamento", "media_movel_20"]].dropna().head(10))

# -----------------------------------------------
# ANÁLISE 3 - MELHOR E PIOR DIA DE CADA AÇÃO
# -----------------------------------------------

print("\n--- Melhor dia de cada ação (maior variação positiva) ---")
melhor_dia = (
    dados.groupby("ticker")["variacao_pct"]
    .idxmax()
)
print(dados.loc[melhor_dia, ["ticker", "data", "fechamento", "variacao_pct"]])

print("\n--- Pior dia de cada ação (maior queda) ---")
pior_dia = (
    dados.groupby("ticker")["variacao_pct"]
    .idxmin()
)
print(dados.loc[pior_dia, ["ticker", "data", "fechamento", "variacao_pct"]])

# -----------------------------------------------
# ANÁLISE 4 - RESUMO GERAL POR AÇÃO
# -----------------------------------------------

print("\n--- Resumo geral por ação ---")
resumo = dados.groupby("ticker").agg(
    preco_medio    = ("fechamento", "mean"),
    preco_minimo   = ("fechamento", "min"),
    preco_maximo   = ("fechamento", "max"),
    variacao_media = ("variacao_pct", "mean"),
    total_dias     = ("data", "count")
).round(2)

print(resumo)

# -----------------------------------------------
# SALVANDO O RESULTADO EM CSV
# -----------------------------------------------

dados.to_csv("dados_analisados.csv", index=False)
print("\n✅ Análise salva em 'dados_analisados.csv'!")