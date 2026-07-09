import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression

# Configuração inicial da página web
st.set_page_config(page_title="Brasileirão ML", page_icon="⚽", layout="wide")

st.title("⚽ Análise Preditiva e Estatística do Brasileirão 2023")
st.markdown("""
Este projeto aplica **Machine Learning (Regressão Linear)** para analisar a eficiência dos times.
A pergunta central do negócio é: *Baseado exclusivamente na força do ataque e da defesa, a pontuação real que o time conquistou foi justa ou ele superou/frustrou as expectativas?*
""")

# 1. Carregando os dados de forma otimizada
@st.cache_data
def carregar_dados():
    # Puxa o dataset que já foi limpo e processado pelas nossas pipelines anteriores
    return pd.read_csv('data/processed/dataset_ml.csv')

df = carregar_dados()

# 2. Treinando o modelo em tempo real (como o dataset é leve, é instantâneo)
X = df[['Gols_Feitos_Media', 'Gols_Sofridos_Media']]
y = df['Pontos']

modelo = LinearRegression()
modelo.fit(X, y)

# 3. Construindo a barra lateral (Sidebar) para filtros do usuário
st.sidebar.header("Filtros da Análise")
# Cria um menu dropdown com os times em ordem alfabética
time_selecionado = st.sidebar.selectbox("Escolha um time para analisar:", df['Time'].sort_values())

# 4. Filtrando os dados do time escolhido no dropdown
dados_time = df[df['Time'] == time_selecionado].iloc[0]
pontos_reais = dados_time['Pontos']

# Fazendo a predição para o time selecionado
X_time = [[dados_time['Gols_Feitos_Media'], dados_time['Gols_Sofridos_Media']]]
pontos_previstos = modelo.predict(X_time)[0]
diferenca = pontos_reais - pontos_previstos

# 5. Exibindo os Resultados Visuais (Dashboards)
st.header(f"Raio-X: {time_selecionado}")

# Cria 3 colunas na tela para colocar as métricas lado a lado
col1, col2, col3 = st.columns(3)

col1.metric("Pontos Reais", int(pontos_reais))
# O 'delta' cria aquela setinha verde (positivo) ou vermelha (negativo) automaticamente
col2.metric("Pontos Esperados (Modelo ML)", round(pontos_previstos, 1), delta=round(diferenca, 1))
col3.metric("Aproveitamento Geral", f"{dados_time['Aproveitamento_Pct']}%")

st.markdown("---")
st.subheader("Base de Dados Processada")
# Exibe o dataframe de forma interativa para o recrutador poder ordenar e filtrar na própria tela
st.dataframe(df[['Posicao', 'Time', 'Pontos', 'Gols_Feitos_Media', 'Gols_Sofridos_Media', 'Aproveitamento_Pct']], use_container_width=True)