# 📈 Análise de Ações da Bolsa Brasileira (B3)

Projeto de análise de dados financeiros desenvolvido em Python,
cobrindo o ciclo completo de dados: coleta, armazenamento, análise e visualização.

---

## 🎯 Objetivo

Coletar, armazenar e analisar dados históricos de ações da B3 (Bolsa Brasileira),
gerando métricas financeiras e visualizações para apoiar a tomada de decisão.

---

## 🛠️ Tecnologias Utilizadas

- **Python 3** — linguagem principal
- **Pandas** — manipulação e análise de dados
- **yFinance** — coleta de dados financeiros reais
- **SQLite3** — banco de dados relacional
- **Matplotlib** — visualização de dados

---

## 📁 Estrutura do Projeto
```
analise_acoes/
│
├── etapa1_coleta.py       # Coleta de dados via yFinance
├── etapa2_banco.py        # Armazenamento em banco SQLite com SQL
├── etapa3_analise.py      # Análise de métricas financeiras
├── etapa4_graficos.py     # Geração de gráficos
│
├── dados_acoes.csv        # Dados brutos coletados
├── dados_analisados.csv   # Dados com métricas calculadas
├── acoes.db               # Banco de dados SQLite
│
├── grafico_fechamento.png    # Evolução do preço de fechamento
├── grafico_media_movel.png   # Média móvel de 20 dias
├── grafico_variacao.png      # Variação percentual diária
└── grafico_barras.png        # Preço médio por ação
```

---

## 📊 Etapas do Projeto

### Etapa 1 — Coleta de Dados (ETL)
Coleta automática de cotações históricas de 2024 das ações
PETR4, VALE3 e ITUB4 utilizando a biblioteca yFinance.

### Etapa 2 — Banco de Dados SQL
Armazenamento dos dados em banco SQLite com criação de tabelas
e consultas SQL (SELECT, GROUP BY, ORDER BY, AVG, MIN, MAX).

### Etapa 3 — Análise de Dados
Cálculo de métricas financeiras com Pandas:
- Variação percentual diária
- Média móvel de 20 dias
- Melhor e pior dia de cada ação
- Resumo geral por ação

### Etapa 4 — Visualização
Geração de 4 gráficos profissionais:
- Evolução do preço de fechamento
- Média móvel de 20 dias
- Variação percentual diária
- Preço médio por ação (barras)

---

## 📈 Gráficos Gerados

### Evolução do Preço de Fechamento
![Fechamento](grafico_fechamento.png)

### Média Móvel de 20 Dias
![Média Móvel](grafico_media_movel.png)

### Variação Percentual Diária
![Variação](grafico_variacao.png)

### Preço Médio por Ação
![Barras](grafico_barras.png)

---

## ▶️ Como Executar

**1. Clone o repositório:**
```bash
git clone https://github.com/LGusttavoo/analise-acoes-b3.git
```

**2. Instale as dependências:**
```bash
pip install yfinance pandas matplotlib
```

**3. Execute as etapas em ordem:**
```bash
python analise_acoes/etapa1_coleta.py
python analise_acoes/etapa2_banco.py
python analise_acoes/etapa3_analise.py
python analise_acoes/etapa4_graficos.py
```

---

## 👨‍💻 Autor

Desenvolvido por **Luis Gustavo** como projeto pessoal de portfólio
durante o curso de Análise e Desenvolvimento de Sistemas (ADS).
