import pandas as pd
import os

# Carrega base bruta
caminho_raw = 'data/raw/brasileirao_2023.csv'
df = pd.read_csv(caminho_raw)

print("Iniciando feature engineering...")

# Cria features relativas por partida
df['Aproveitamento_Pct'] = (df['Pontos'] / (df['Partidas_Jogadas'] * 3)) * 100
df['Gols_Feitos_Media'] = df['Gols_Pro'] / df['Partidas_Jogadas']
df['Gols_Sofridos_Media'] = df['Gols_Contra'] / df['Partidas_Jogadas']

# Transforma dados absolutos em booleanos/categorias para facilitar o modelo
# 1 se for o Flamengo (alvo de analise), 0 para os outros
df['Is_Flamengo'] = df['Time'].apply(lambda x: 1 if x == 'Flamengo' else 0)

# Arredonda as casas decimais pra manter o dataset limpo
colunas_float = ['Aproveitamento_Pct', 'Gols_Feitos_Media', 'Gols_Sofridos_Media']
df[colunas_float] = df[colunas_float].round(2)

print("\nFeatures geradas. Amostra dos dados:")
print(df[['Time', 'Aproveitamento_Pct', 'Gols_Feitos_Media', 'Is_Flamengo']].head())

# exporta base processada pronta pro ML
os.makedirs('data/processed', exist_ok=True)
caminho_processed = 'data/processed/dataset_ml.csv'
df.to_csv(caminho_processed, index=False)

print(f"\nDataset final salvo em: {caminho_processed}")