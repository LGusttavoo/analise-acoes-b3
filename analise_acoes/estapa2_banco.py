import pandas as pd # pyright: ignore[reportMissingModuleSource]
import sqlite3

# Conectando ao Banco de Dados.
conexao = sqlite3.connect("acoes.db")

#Executando os comandos SQL com o "cursor"
cursor = conexao.cursor()

# Criando a tabela 
cursor.execute("""
    CREATE TABLE IF NOT EXISTS cotacoes (
        id          INTEGER PRIMARY KEY AUTOINCREMENT,
        data        TEXT,
        ticker      TEXT,
        abertura    REAL,
        maxima      REAL,
        minima      REAL,
        fechamento  REAL,
        volume      INTEGER
   )
""")

print(" Tabela criada com sucesso!")

# Carregando os dados do csv(gerado na etapa1)
dados = pd.read_csv("dados_acoes.csv")

# Verificando colunas que vieram do yfinance
print("\n Colunas disponiveis:", dados.columns.tolist( ))
print(dados.head())

# inserindo dados na tabela

inseridos = 0

#Percorrendo cada linha do dataFrame com o "for"
for _, linha in dados.iterrows():
    cursor.execute("""
        INSERT INTO cotacoes(data, ticker, abertura, maxima, minima, fechamento, volume)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        str(linha["Date"]),
        str(linha["Ticker"]),
        float(linha["Open"]),
        float(linha["High"]),
        float(linha["Low"]),
        float(linha["Close"]),
        int(linha["Volume"]),
    ))
    inseridos +=1

# Confirmando as inserções no Banco 
conexao.commit()
print(f"{inseridos} registros inseridos no banco de dados!")

# Consultando os bancos com SQL

print("\n--- Consulta 1: Primeiros 5 registros ---")
cursor.execute("SELECT * FROM cotacoes LIMIT 5")
for linha in cursor.fetchall():
    print(linha)

print("\n--- Consulta 2: Média de fechamento por ação ---")
cursor.execute("""
    SELECT ticker,
           ROUND(AVG(fechamento), 2) AS media_fechamento,
           ROUND(MIN(fechamento), 2) AS minima_historica,
           ROUND(MAX(fechamento), 2) AS maxima_historica
    FROM cotacoes
    GROUP BY ticker
    ORDER BY media_fechamento DESC
""")
for linha in cursor.fetchall():
    print(linha)

print("\n--- Consulta 3: Os 5 maiores volumes de negociação ---")
cursor.execute("""
    SELECT data, ticker, volume
    FROM cotacoes
    ORDER BY volume DESC
    LIMIT 5
""")
for linha in cursor.fetchall():
    print(linha)

# Fechamos a conexão com o banco
conexao.close()
print("\n✅ Banco de dados 'acoes.db' salvo com sucesso!")