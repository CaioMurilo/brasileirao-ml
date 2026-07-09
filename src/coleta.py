import pandas as pd
from io import StringIO
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os

print("1. Iniciando o navegador (Undetected ChromeDriver)...")
# Configura o navegador otimizado para não ser detectado
opcoes = uc.ChromeOptions()
navegador = uc.Chrome(options=opcoes)

url = "https://fbref.com/en/comps/24/2023/2023-Campeonato-Brasileiro-Serie-A-Stats"
print("2. Acessando a página...")
navegador.get(url)

print("3. Aguardando a tabela carregar...")
try:
    # Mantemos a espera inteligente de 20 segundos
    WebDriverWait(navegador, 20).until(
        EC.presence_of_element_located((By.TAG_NAME, "table"))
    )
    print("-> Tabela detectada na página!")
except Exception as e:
    print("-> Tempo esgotado! A tabela não carregou. Verifique a tela do navegador.")

print("4. Capturando o HTML...")
html = navegador.page_source
navegador.quit()

print("5. Extraindo tabelas com Pandas...")
try:
    # O Pandas vai buscar especificamente a tabela que contém a coluna "Squad"
    tabelas = pd.read_html(StringIO(html), flavor="html5lib", match="Squad")
    # A tabela principal de classificação
    df_classificacao = tabelas[0]

    print("6. Iniciando Limpeza de Dados (Data Wrangling)...")
    
    # A. Removendo colunas que não geram valor preditivo matemático neste momento
    colunas_inuteis = ['Notes', 'Top Team Scorer', 'Goalkeeper']
    df_limpo = df_classificacao.drop(columns=colunas_inuteis, errors='ignore')

    # B. Renomeando as colunas para o Português (Padronização do Projeto)
    renomear = {
        'Rk': 'Posicao',
        'Squad': 'Time',
        'MP': 'Partidas_Jogadas',
        'W': 'Vitorias',
        'D': 'Empates',
        'L': 'Derrotas',
        'GF': 'Gols_Pro',
        'GA': 'Gols_Contra',
        'GD': 'Saldo_Gols',
        'Pts': 'Pontos',
        'Pts/MP': 'Pontos_por_Partida',
        'Attendance': 'Publico_Medio'
    }
    df_limpo = df_limpo.rename(columns=renomear)

    print("\nDados limpos e padronizados com sucesso! Veja as 5 primeiras linhas:")
    print(df_limpo.head())

    print("\n7. Salvando os dados localmente...")
    # C. Criando a estrutura de pastas profissional para os dados
    os.makedirs('data/raw', exist_ok=True)
    
    # D. Exportando o DataFrame para um arquivo CSV
    caminho_arquivo = 'data/raw/brasileirao_2023.csv'
    df_limpo.to_csv(caminho_arquivo, index=False)
    print(f"Sucesso Total! Arquivo gerado em: {caminho_arquivo}")
    
except ValueError:
    print("Erro: O Pandas ainda não encontrou tabelas. O bloqueio persistiu.")
except ValueError:
    print("Erro: O Pandas ainda não encontrou tabelas. O bloqueio persistiu.")