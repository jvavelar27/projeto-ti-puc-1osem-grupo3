# Fatores relacionados a problemas cardiovasculares

Projeto de Ciência de Dados (PUC Minas, Unidade Praça da Liberdade) que investiga quais características de saúde e demográficas estão associadas ao **histórico relatado de doença coronariana ou infarto** (`HeartDiseaseorAttack`) na base *Diabetes Health Indicators* (BRFSS 2015), e compara três modelos de classificação: Árvore de Decisão, Regressão Logística e Gradient Boosting.

**Integrantes:** Flavio Caetano Costa, Joao Vitor Avelar Marçal, Lucas Albuquerque Ramos Moreira e Matos e Gabriel de Castro Sodre. **Professor:** Gabriel Barbosa da Fonseca.

> 📄 **Comece pelo [relatório final](relatorio_final.md)** (também em [PDF](relatorio_final.pdf)). Ele integra todas as etapas do projeto.

## Resultado em uma frase

Saúde geral percebida, idade, AVC, sexo, colesterol alto e pressão alta são os fatores mais associados ao desfecho em todas as técnicas. O melhor modelo (Gradient Boosting) obtém F1 de 42,2% (precisão de 34,4% e recall de 54,7%), com vantagem pequena sobre a Regressão Logística (+0,6 ponto de F1). Os modelos servem para priorizar risco (os 20% de maior risco concentram 65% dos casos), não para diagnóstico.

## Estrutura do repositório

```
.
├── relatorio_final.md / .pdf      Relatório final (Sprint 5)
├── README.md                      Este arquivo
├── requirements.txt               Dependências Python
├── Sprint_4_grupo3.ipynb          Notebook: ajuste de hiperparâmetros, limiar, métricas e figuras (Colab)
├── dados/
│   ├── diabetes_012_health_indicators_BRFSS2015.csv              Base principal (253.680 x 22)
│   ├── diabetes_binary_health_indicators_BRFSS2015.csv           Versão com diabetes binário (não usada nos modelos)
│   ├── diabetes_binary_5050split_health_indicators_BRFSS2015.csv Versão balanceada (não usada nos modelos)
│   └── preprocessados/            Treino e teste já transformados (gerados por scripts/01_preparar_dados.py)
├── scripts/
│   ├── 01_preparar_dados.py       Gera as tabelas pré-processadas
│   └── 02_analise_final.py        Reproduz os modelos finais e gera a análise da Sprint 5
├── docs/relatorios_parciais/      Relatório parcial das Sprints 2 e 3 (report.md e .pdf) e documentacao_sprint4.md
├── resultados_sprint2_3/          Sprints 2 e 3: figuras, tabelas e preprocessamento_sprint3.py
├── resultados_sprint4/            Sprint 4: tabelas, figuras, modelos ajustados (.joblib) e configuração final
└── resultados_sprint5/            Sprint 5: conferência, bootstrap, subgrupos, curva de ganho e figuras
```

## Como reproduzir

Testado com Python 3.13 (versões recentes do Python 3 devem funcionar). Todos os comandos são executados a partir da **raiz do repositório**.

```bash
pip install -r requirements.txt
```

**1. Tabelas pré-processadas** (segundos):

```bash
python scripts/01_preparar_dados.py
```

Lê `dados/diabetes_012_health_indicators_BRFSS2015.csv` e grava `dados/preprocessados/treino_preprocessado.csv`, `teste_preprocessado.csv` e `parametros_preprocessamento.json` (divisão 80/20 estratificada com `random_state=42`; IMC winsorizado nos percentis 1 e 99 do treino; `log(1+x)` em `PhysHlth`).

**2. Resultados finais e análise de erros** (cerca de 1 minuto):

```bash
python scripts/02_analise_final.py
```

Reajusta os três modelos com os hiperparâmetros e limiares de `resultados_sprint4/configuracao_final.json`, confere as métricas contra `resultados_sprint4/tabela_comparativa_teste.csv` (`resultados_sprint5/conferencia_metricas_finais.csv` deve mostrar diferença 0,00) e grava em `resultados_sprint5/` as matrizes de confusão, os intervalos de confiança por *bootstrap*, o desempenho por subgrupo, o perfil dos erros e a curva de ganho.

**3. Pré-processamento e experimentos das Sprints 2 e 3** (opcional):

```bash
python resultados_sprint2_3/preprocessamento_sprint3.py dados/diabetes_012_health_indicators_BRFSS2015.csv
```

Regera as tabelas `sprint3_*.csv` e as figuras `figuras/s3_*.png`.

**4. Ajuste de hiperparâmetros da Sprint 4** (opcional, alguns minutos):
abra `Sprint_4_grupo3.ipynb` no [Google Colab](https://colab.research.google.com/github/jvavelar27/projeto-ti-puc-1osem-grupo3/blob/main/Sprint_4_grupo3.ipynb) e execute as células em ordem. O notebook baixa a base do Kaggle com `kagglehub` e salva os resultados em `/content/resultados_sprint4` (os arquivos já estão versionados em `resultados_sprint4/`).

## Dados

Os dados vêm do [*Diabetes Health Indicators Dataset*](https://www.kaggle.com/datasets/alexteboul/diabetes-health-indicators-dataset) (Kaggle), derivado da pesquisa BRFSS 2015 do CDC (EUA). São dados autorrelatados e anônimos. Os três arquivos CSV originais estão em `dados/`; apenas o de nome `diabetes_012_...` foi usado nos modelos.

## Aviso

Este é um trabalho acadêmico e exploratório. Os modelos **não** têm finalidade diagnóstica nem permitem inferir causa e efeito.
