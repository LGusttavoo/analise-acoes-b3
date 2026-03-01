import yfinance as yf # type: ignore
import pandas as pd # pyright: ignore[reportMissingModuleSource]

acoes = ["PETR4.SA", "VALE3.SA", "ITUB4.SA"]
data_inicio = "2024-01-01"
data_fim    = "2024-12-31"

lista_dados = []

for ticker in acoes:
    print(f"Coletando dados de {ticker}...")

    df = yf.download(ticker, start=data_inicio, end=data_fim, auto_adjust=True)

    # Garante que as colunas são simples (sem múltiplos níveis)
    df.columns = df.columns.get_level_values(0)

    # Adiciona o nome da ação como coluna
    df["Ticker"] = ticker

    lista_dados.append(df)

# Junta tudo em um DataFrame
dados = pd.concat(lista_dados)
dados = dados.reset_index()

# Renomeia a coluna de data
dados = dados.rename(columns={"index": "Date", "Datetime": "Date"})

# Mostra as primeiras linhas
print(dados.head())

# Salva o CSV
dados.to_csv("dados_acoes.csv", index=False)
print("\n✅ Dados salvos com sucesso!")