import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# Carrega os dados processados na etapa anterior
caminho_dados = 'data/processed/dataset_ml.csv'
df = pd.read_csv(caminho_dados)

print("1. Preparando os dados para o modelo...")
# Define as variáveis independentes (Features - X) e a dependente (Target - y)
# O objetivo é prever os Pontos usando as médias de gols marcados e sofridos
X = df[['Gols_Feitos_Media', 'Gols_Sofridos_Media']]
y = df['Pontos']

# Divide os dados: 80% para treinar o algoritmo, 20% para testar se ele realmente aprendeu
X_treino, X_teste, y_treino, y_teste = train_test_split(X, y, test_size=0.2, random_state=42)

print("2. Treinando a Regressão Linear...")
modelo = LinearRegression()
modelo.fit(X_treino, y_treino)

print("3. Avaliando a precisão do algoritmo...")
previsoes = modelo.predict(X_teste)
erro_medio = mean_absolute_error(y_teste, previsoes)
r2 = r2_score(y_teste, previsoes)

print(f"-> Erro Médio Absoluto (MAE): {erro_medio:.2f} pontos")
print(f"-> R² Score: {r2:.2f} (1.0 seria a pontuação perfeita)")

print("\n4. Insight de Negócio: O Flamengo rendeu o esperado no campeonato?")
# Isola as métricas de ataque e defesa exclusivas do Flamengo
dados_fla = df[df['Is_Flamengo'] == 1][['Gols_Feitos_Media', 'Gols_Sofridos_Media']]
pontos_reais_fla = df[df['Is_Flamengo'] == 1]['Pontos'].values[0]

# Pede à IA para prever a pontuação justa com base nesses números
pontos_previstos_fla = modelo.predict(dados_fla)[0]

print(f"Pontos Reais: {pontos_reais_fla}")
print(f"Pontos Previstos (Matematicamente): {pontos_previstos_fla:.1f}")

diferenca = pontos_reais_fla - pontos_previstos_fla
if diferenca > 0:
    print(f"Conclusão: O clube foi extremamente eficiente e superou a expectativa do modelo em {diferenca:.1f} pontos.")
else:
    print(f"Conclusão: A equipe rendeu abaixo do que os seus números de ataque/defesa sugeriam ({diferenca:.1f} pontos).")