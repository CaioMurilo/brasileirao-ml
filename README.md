# Análise Preditiva e Estatística do Brasileirão 2023

![Status do Projeto](https://img.shields.io/badge/status-conclu%C3%ADdo-success)
![Python Version](https://img.shields.io/badge/python-3.13-blue)
![Framework](https://img.shields.io/badge/framework-Streamlit-red)

Este projeto de Ciência de Dados aplica técnicas avançadas de Web Scraping, Engenharia de Atributos (Feature Engineering) e Machine Learning para analisar o desempenho e prever a pontuação justa de equipes no Campeonato Brasileiro de 2023, com um foco analítico detalhado sobre a performance do Flamengo (vulgo Mengão).

---

## O Problema de Negócio e Dados

No ambiente corporativo e de análise esportiva, avaliar o sucesso de uma entidade baseando-se apenas em resultados binários (vitória/derrota) omite o nível de eficiência real da operação. 

Este projeto resolve esse problema de opacidade analítica ao responder à seguinte pergunta: **Com base na força estatística do ataque e da defesa, qual seria a pontuação matematicamente justa de um time?** A aplicação identifica se uma equipe superou as expectativas do modelo (eficiência tática/competitiva) ou se pontuou abaixo do que o volume de jogo justificaria, entregando um diagnóstico preciso aplicável para tomadas de decisão e scouting.

---

## Arquitetura do Projeto e Pipeline de Dados

O projeto foi construído seguindo os princípios de design de software modular, dividindo as responsabilidades em pipelines independentes:

```text
[FBref Web Scraping] 
       │ (Undetected ChromeDriver / Evasão de Anti-bot)
       ▼
[data/raw/brasileirao_2023.csv] 
       │ (Pipeline de Limpeza e Data Wrangling)
       ▼
[data/processed/dataset_ml.csv] 
       │ (Feature Engineering: Métricas Relativas e Variáveis Dummy)
       ▼
[Modelagem Preditiva] ──► [Interface Web Interativa]
(Regressão Linear / Sklearn)   (Streamlit Dashboard)
```

---

## Tecnologias e Bibliotecas Utilizadas

- Linguagem Principal: Python 3.13

- Manipulação de Dados: Pandas

- Coleta e Infraestrutura: Selenium & Undetected-Chromedriver

- Parsing de HTML: BeautifulSoup4 & html5lib

- Machine Learning: Scikit-learn

- Visualização de Dados: Matplotlib & Seaborn

- Interface de Usuário (Frontend): Streamlit

---

## Como Executar o Projeto

Para clonar, instalar as dependências e rodar o projeto em sua máquina local, certifique-se de ter o Python instalado e execute os comandos abaixo no terminal:

1. Clonar o Repositório (no terminal da IDE):

```text
git clone [https://github.com/SEU_USUARIO/brasileirao-ml.git](https://github.com/SEU_USUARIO/brasileirao-ml.git)
cd brasileirao-ml
```

2. Configurar o Ambiente Virtual (Isolamento de Dependências - ainda no terminal da IDE):

```text
# Criação do ambiente
python -m venv venv

# Ativação (Windows)
.\venv\Scripts\activate

# Ativação (Linux/Mac)
source venv/bin/activate
```

3. Instalar Dependências do Sistema (no terminal da IDE):

```text
pip install -r requirements.txt
```

4. Executar a Aplicação Web (no terminal da IDE):

```text
streamlit run app.py
```

A aplicação abrirá automaticamente no seu navegador padrão através do endereço local http://localhost:8501.
