import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------------------------
# CARREGANDO OS DADOS ANALISADOS DA ETAPA 3
# -----------------------------------------------

dados = pd.read_csv("dados_analisados.csv")

# Converte a coluna data para o formato de data do pandas
dados["data"] = pd.to_datetime(dados["data"])

print("✅ Dados carregados com sucesso!")

# -----------------------------------------------
# GRÁFICO 1 - EVOLUÇÃO DO PREÇO DE FECHAMENTO
# -----------------------------------------------

plt.figure(figsize=(14, 6))

# Plota uma linha para cada ação
for ticker in dados["ticker"].unique():
    df_ticker = dados[dados["ticker"] == ticker]
    plt.plot(df_ticker["data"], df_ticker["fechamento"], label=ticker)

plt.title("Evolução do Preço de Fechamento - 2024")
plt.xlabel("Data")
plt.ylabel("Preço (R$)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("grafico_fechamento.png")
plt.show()
print("✅ Gráfico 1 salvo!")

# -----------------------------------------------
# GRÁFICO 2 - MÉDIA MÓVEL DE 20 DIAS
# -----------------------------------------------

plt.figure(figsize=(14, 6))

for ticker in dados["ticker"].unique():
    df_ticker = dados[dados["ticker"] == ticker].dropna(subset=["media_movel_20"])
    plt.plot(df_ticker["data"], df_ticker["media_movel_20"], label=ticker)

plt.title("Média Móvel de 20 Dias - 2024")
plt.xlabel("Data")
plt.ylabel("Preço Médio (R$)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("grafico_media_movel.png")
plt.show()
print("✅ Gráfico 2 salvo!")

# -----------------------------------------------
# GRÁFICO 3 - VARIAÇÃO PERCENTUAL DIÁRIA
# -----------------------------------------------

plt.figure(figsize=(14, 6))

for ticker in dados["ticker"].unique():
    df_ticker = dados[dados["ticker"] == ticker].dropna(subset=["variacao_pct"])
    plt.plot(df_ticker["data"], df_ticker["variacao_pct"], label=ticker, alpha=0.7)

plt.axhline(y=0, color="black", linestyle="--", linewidth=0.8)
plt.title("Variação Percentual Diária - 2024")
plt.xlabel("Data")
plt.ylabel("Variação (%)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("grafico_variacao.png")
plt.show()
print("✅ Gráfico 3 salvo!")

# -----------------------------------------------
# GRÁFICO 4 - PREÇO MÉDIO POR AÇÃO (BARRAS)
# -----------------------------------------------

resumo = dados.groupby("ticker")["fechamento"].mean().round(2)

plt.figure(figsize=(8, 5))
plt.bar(resumo.index, resumo.values, color=["#1f77b4", "#ff7f0e", "#2ca02c"]) # type: ignore
plt.title("Preço Médio de Fechamento por Ação - 2024")
plt.xlabel("Ação")
plt.ylabel("Preço Médio (R$)")
plt.grid(axis="y")
plt.tight_layout()
plt.savefig("grafico_barras.png")
plt.show()
print("✅ Gráfico 4 salvo!")

print("\n✅ Todos os gráficos foram gerados e salvos!")