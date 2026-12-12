# Fatores relacionados a problemas cardiovasculares — Relatório final

**Flavio Caetano Costa**\
**Joao Vitor Avelar Marçal**\
**Lucas Albuquerque Ramos Moreira e Matos**\
**Gabriel de Castro Sodre**

Professor: **Prof. Gabriel Barbosa da Fonseca**

*Curso de Ciência de Dados, Unidade Praça da Liberdade — Instituto de Informática e Ciências Exatas, Pontifícia Universidade Católica de Minas Gerais (PUC Minas), Belo Horizonte – MG – Brasil*

---

**Resumo.** Este trabalho investiga, com a base *Diabetes Health Indicators* (BRFSS 2015, 253.680 respondentes), quais características de saúde e demográficas estão associadas ao histórico relatado de doença coronariana ou infarto (`HeartDiseaseorAttack`, 9,42% da base). Após análise exploratória, preparação dos dados e seleção de 12 atributos, foram treinados e comparados três classificadores: Árvore de Decisão, Regressão Logística e Gradient Boosting. Os três separam bem os casos (ROC AUC entre 0,84 e 0,85), com o Gradient Boosting ligeiramente à frente (F1 de 42,2%, precisão de 34,4% e recall de 54,7% no conjunto de teste). A diferença entre os modelos, porém, é de menos de um ponto de F1 entre o Gradient Boosting e a Regressão Logística. Saúde geral percebida, faixa etária, AVC, sexo, colesterol alto e pressão alta aparecem como os fatores mais associados ao desfecho em todas as técnicas usadas. Os modelos funcionam como instrumento exploratório de priorização, não de diagnóstico: com 34% de precisão e 55% de recall, erram muito, principalmente entre os mais jovens e entre pessoas que se declaram saudáveis.

---

## Sumário

1. [Contextualização e definição do problema](#1-contextualização-e-definição-do-problema)
2. [Objetivos e pergunta orientada a dados](#2-objetivos-e-pergunta-orientada-a-dados)
3. [Descrição da base de dados](#3-descrição-da-base-de-dados)
4. [Análise exploratória dos dados](#4-análise-exploratória-dos-dados)
5. [Seleção de atributos, preparação e transformação dos dados](#5-seleção-de-atributos-preparação-e-transformação-dos-dados)
6. [Algoritmos utilizados e justificativas](#6-algoritmos-utilizados-e-justificativas)
7. [Metodologia de treinamento e avaliação](#7-metodologia-de-treinamento-e-avaliação)
8. [Resultados, comparação e discussão](#8-resultados-comparação-e-discussão)
9. [Em que medida a pergunta inicial foi respondida](#9-em-que-medida-a-pergunta-inicial-foi-respondida)
10. [Conclusões, limitações e trabalhos futuros](#10-conclusões-limitações-e-trabalhos-futuros)
11. [Reprodutibilidade e organização do repositório](#11-reprodutibilidade-e-organização-do-repositório)
12. [Referências](#12-referências)

---

## 1. Contextualização e definição do problema

Doenças cardiovasculares são um problema importante de saúde pública e estão relacionadas a diferentes condições clínicas e hábitos de vida. Pesquisas populacionais de saúde reúnem, para muitas pessoas, informações sobre condições crônicas, hábitos e características demográficas, o que permite observar quais características aparecem juntas na população.

O problema investigado é **identificar quais características presentes na base aparecem com maior frequência entre pessoas que relatam doença cardíaca coronariana ou infarto** e avaliar até que ponto algoritmos de aprendizado de máquina conseguem reconhecer esse perfil a partir dessas características.

**Público-alvo.** (i) Estudantes e docentes de Ciência de Dados e áreas afins, que usam o trabalho para entender o fluxo completo de um projeto (exploração → preparação → modelagem → avaliação); (ii) profissionais e pesquisadores de saúde pública e epidemiologia, que usam os resultados de forma exploratória; (iii) gestores de programas de prevenção, interessados em saber quais fatores aparecem mais associados ao desfecho. O trabalho **não** se destina a pacientes nem ao autodiagnóstico. O detalhamento de personas e do mapa de *stakeholders* está em [`docs/relatorios_parciais/report.md`](docs/relatorios_parciais/report.md).

**Escopo e delimitações.** O projeto usa apenas a base escolhida, com foco na variável `HeartDiseaseorAttack`. Não se fazem diagnósticos médicos, recomendações de tratamento nem afirmações de causa e efeito. O diabetes, tema original da base, entra apenas como um dos fatores explicativos. Uma segunda base (BRFSS 2021), citada no planejamento inicial, não foi utilizada, para manter os experimentos simples e reprodutíveis.

## 2. Objetivos e pergunta orientada a dados

**Pergunta orientada a dados:** *quais fatores de saúde, hábitos de vida e características dos participantes estão relacionados à ocorrência de doença cardíaca ou ataque cardíaco na base analisada, e com que qualidade um modelo de classificação consegue identificar esses casos?*

**Objetivo geral.** Analisar a base para identificar relações entre o histórico de doença cardíaca ou infarto e as demais características dos participantes, e avaliar modelos de classificação para esse desfecho.

**Objetivos específicos.**

1. Descrever a ocorrência de doença cardíaca ou infarto na base (Sprint 2).
2. Comparar essa ocorrência com pressão alta, colesterol, tabagismo, IMC, atividade física, idade e outras variáveis (Sprint 2).
3. Avaliar a qualidade dos dados e preparar um conjunto de atributos para modelagem, justificando cada decisão (Sprint 3).
4. Treinar, ajustar e comparar modelos de classificação (Sprints 2 e 4).
5. Interpretar os resultados, incluindo acertos, falhas e limitações, e verificar em que medida respondem à pergunta inicial (Sprint 5).

## 3. Descrição da base de dados

**Fonte.** *Diabetes Health Indicators Dataset*, disponível no Kaggle ([link](https://www.kaggle.com/datasets/alexteboul/diabetes-health-indicators-dataset)), derivado da pesquisa telefônica *Behavioral Risk Factor Surveillance System* (BRFSS) de 2015, conduzida nos Estados Unidos. Os dados são **autorrelatados** e anônimos.

**Arquivos no repositório** (pasta [`dados/`](dados/)):

| Arquivo | Registros | Uso neste trabalho |
|---|---:|---|
| `diabetes_012_health_indicators_BRFSS2015.csv` | 253.680 | **Base principal**, usada em todos os experimentos (22 colunas) |
| `diabetes_binary_health_indicators_BRFSS2015.csv` | 253.680 | Versão com diabetes binário; apenas disponibilizada |
| `diabetes_binary_5050split_health_indicators_BRFSS2015.csv` | 70.692 | Versão balanceada para diabetes; apenas disponibilizada |

O **alvo** é `HeartDiseaseorAttack` (0 = não relatou; 1 = relatou doença coronariana ou infarto). A base não tem valores ausentes nem códigos fora do domínio (verificado na Sprint 3).

**Dicionário de dados da base principal** (a última coluna indica se o atributo entrou no modelo final):

| Atributo | Significado | Tipo | No modelo final |
|---|---|---|:-:|
| `HeartDiseaseorAttack` | Histórico de doença coronariana ou infarto (**alvo**) | Binário | — |
| `Diabetes_012` | Sem diabetes / pré-diabetes / diabetes (0, 1, 2) | Ordinal | ✔ |
| `HighBP` | Pressão alta | Binário | ✔ |
| `HighChol` | Colesterol alto | Binário | ✔ |
| `CholCheck` | Exame de colesterol nos últimos 5 anos | Binário | |
| `BMI` | Índice de Massa Corporal | Inteiro | ✔ |
| `Smoker` | Fumou ao menos 100 cigarros na vida | Binário | ✔ |
| `Stroke` | Histórico de AVC | Binário | ✔ |
| `PhysActivity` | Atividade física nos últimos 30 dias | Binário | |
| `Fruits` / `Veggies` | Consumo diário de frutas / vegetais | Binário | |
| `HvyAlcoholConsump` | Consumo elevado de álcool | Binário | |
| `AnyHealthcare` | Possui cobertura de saúde | Binário | |
| `NoDocbcCost` | Deixou de ir ao médico por custo | Binário | |
| `GenHlth` | Saúde geral percebida (1 = excelente … 5 = ruim) | Ordinal | ✔ |
| `MentHlth` | Dias de saúde mental ruim (0–30) | Inteiro | |
| `PhysHlth` | Dias de saúde física ruim (0–30) | Inteiro | ✔ |
| `DiffWalk` | Dificuldade para caminhar ou subir escadas | Binário | ✔ |
| `Sex` | Sexo registrado (0 = feminino, 1 = masculino) | Binário | ✔ |
| `Age` | Faixa etária em 13 categorias (1 = 18–24 … 13 = 80 ou mais) | Ordinal | ✔ |
| `Education` | Escolaridade (1–6) | Ordinal | |
| `Income` | Faixa de renda anual (1–8) | Ordinal | ✔ |

**Adequação da base.** Ela contém diretamente o desfecho de interesse e vários fatores que podem ser comparados com ele, em volume suficiente (253 mil registros) para treinar e testar modelos. Suas limitações (autorrelato, corte transversal, uma só pesquisa, de um só país e ano) são discutidas na seção 10.

## 4. Análise exploratória dos dados

*(Sprint 2. Código e figuras em [`resultados_sprint2_3/`](resultados_sprint2_3/).)*

**Distribuição do alvo.** 23.893 registros (**9,42%**) relatam o histórico e 229.787 (90,58%) não. A base é, portanto, **desbalanceada**: um classificador que respondesse sempre "não" teria cerca de 90,6% de acurácia e recall zero. Por isso a acurácia não é usada isoladamente neste trabalho.

![Distribuição do alvo](resultados_sprint2_3/figuras/01_distribuicao_alvo.png)

**IMC.** Média 28,38, mediana 27, desvio padrão 6,61, mínimo 12 e máximo 98. O histograma mostra uma cauda longa de valores muito altos (466 registros do treino têm IMC acima de 70, o que sugere erros de autorrelato).

![Histograma do IMC](resultados_sprint2_3/figuras/02_histograma_imc.png)

**Faixa etária.** A proporção de pessoas com histórico cresce de forma praticamente monótona com a idade: de cerca de 0,5% na faixa 1 (18–24 anos) a 24,0% na faixa 13 (80 anos ou mais).

![Percentual por faixa etária](resultados_sprint2_3/figuras/03_idade_porcentagem.png)

**Comparação entre grupos.** A tabela mostra o percentual com histórico cardíaco em cada grupo da base completa:

| Característica | Sem a característica | Com a característica |
|---|---:|---:|
| Pressão alta | 4,12% | **16,47%** |
| Colesterol alto | 4,89% | **15,57%** |
| Histórico de AVC | 8,20% | **38,25%** |
| Dificuldade para caminhar | 6,62% | **23,23%** |
| Tabagismo (≥ 100 cigarros) | 6,44% | 13,17% |
| Atividade física recente | 13,91% | **7,97%** (com atividade) |
| Sexo | 7,19% (feminino) | 12,25% (masculino) |

Também crescem com o desfecho: o diabetes (7,2% sem diabetes, 14,3% com pré-diabetes e 22,3% com diabetes), os dias de saúde física ruim (6,6% com 0 dias a 24,2% com 30 dias) e a pior percepção de saúde geral (2,2% em `GenHlth` = 1 a 34,0% em `GenHlth` = 5). A renda tem relação inversa (15,8% a 18,6% nas rendas mais baixas contra 5,1% na mais alta). A escolaridade segue padrão parecido (de 19,2% no nível 2 a 6,6% no nível 6) e é correlacionada com a renda (0,45), por isso foi removida na seleção de atributos.

![Comparação de fatores](resultados_sprint2_3/figuras/04_comparacao_fatores.png)

**Leitura.** Há diferenças grandes entre os grupos, mas elas **não provam que uma característica provoca a outra**: idade, por exemplo, está associada a quase todos os fatores ao mesmo tempo. Isso motiva o uso de modelos multivariados, que avaliam os fatores em conjunto.

## 5. Seleção de atributos, preparação e transformação dos dados

*(Sprint 3. Script: [`resultados_sprint2_3/preprocessamento_sprint3.py`](resultados_sprint2_3/preprocessamento_sprint3.py); tabelas `sprint3_*.csv`.)*

**Regra metodológica.** Todas as transformações aprendem seus parâmetros (medianas, percentis, médias e desvios) **somente com o conjunto de treino**, dentro de um `Pipeline` do scikit-learn, e só depois são aplicadas ao teste, o que evita vazamento de dados. O *split* é fixo: 80% treino (202.944 registros) e 20% teste (50.736), estratificado pelo alvo, com `random_state=42`.

**Diagnóstico da base e decisões:**

| Questão | Achado | Decisão |
|---|---|---|
| Valores ausentes | 0 células vazias | Nada a tratar; `SimpleImputer(mediana)` mantido no pipeline como proteção |
| Códigos inválidos | Nenhum | — |
| Outliers do IMC | Máximo de 98; 3,88% do treino fora do critério do IQR; valores > 70 têm taxa de histórico *abaixo* da média (6,65%), compatível com erro de autorrelato | **Winsorização** nos percentis 1 e 99 do treino (18 e 50); nenhuma linha removida |
| `PhysHlth` e `MentHlth` | 63% e 69% de zeros; assimetria 2,21 e 2,72 | `log(1 + x)` em `PhysHlth` (assimetria cai para 1,25) |
| Duplicatas | 23.899 linhas (9,42%), com apenas 0,74% de positivos | **Mantidas**: respostas anônimas; removê-las elevaria a prevalência de 9,42% para 10,32% e distorceria a população |
| Codificação | Todas as variáveis já são numéricas e as ordinais têm relação quase monótona com o alvo | Código ordinal mantido; *one-hot* testado, sem ganho |
| Escalonamento | Escalas muito diferentes (IMC 12–98 contra variáveis 0/1) | `StandardScaler` **só na Regressão Logística**; árvores são invariantes à escala |
| Seleção de atributos | Informação mútua com o alvo, importância na árvore, coeficientes e correlações | **Removidos** `Education` e `PhysActivity`; **incluídos** `DiffWalk`, `PhysHlth` e `Diabetes_012`; demais (`MentHlth`, `CholCheck`, `Fruits`, `Veggies`, `HvyAlcoholConsump`, `AnyHealthcare`, `NoDocbcCost`) mantidos de fora (informação mútua ≤ 0,0024) |
| Multicolinearidade | Maior correlação entre atributos finais: 0,52 (`GenHlth`–`PhysHlth`); VIF máximo 1,8 | Nenhum atributo removido |

**Conjunto final (12 atributos):** `HighBP`, `HighChol`, `BMI` (winsorizado), `Smoker`, `Stroke`, `GenHlth`, `Age`, `Sex`, `Income`, `DiffWalk`, `PhysHlth` (log) e `Diabetes_012`.

![Seleção de atributos](resultados_sprint2_3/figuras/s3_03_selecao_atributos.png)

**Efeito do pré-processamento.** Repetindo o treinamento da Sprint 2 e acrescentando uma técnica por vez (teste único, mesmos hiperparâmetros):

| Experimento | Árvore (F1) | Regressão Logística (F1) |
|---|---:|---:|
| E0 — Sprint 2 (11 atributos, sem tratamento) | 34,72% | 37,10% |
| E1 — + winsorização do IMC | 34,72% | 37,12% |
| E2 — + remoção de `Education` e `PhysActivity` | 34,72% | 37,09% |
| **E3 — + `DiffWalk`, `PhysHlth` (log), `Diabetes_012` (final)** | **35,47%** | **37,82%** |

Como essas comparações usam o conjunto de teste, elas foram conferidas por validação cruzada de 5 partições (refeita dentro de cada partição). O ganho da Regressão Logística se confirma, mas é pequeno (F1 de 37,08% ± 0,38 para 37,58% ± 0,40), e o ganho da árvore **não** se confirma (34,71% → 34,67%). A conclusão é que o pré-processamento melhorou principalmente a **qualidade e a documentação** do pipeline, e muito pouco o desempenho.

**Tabelas pré-processadas.** Para consulta, o script [`scripts/01_preparar_dados.py`](scripts/01_preparar_dados.py) gera, em [`dados/preprocessados/`](dados/preprocessados/), as tabelas de treino e teste já transformadas (12 atributos + alvo; IMC winsorizado e `PhysHlth` em `log(1+x)`) e um arquivo com os parâmetros aprendidos no treino. A padronização não é aplicada nessas tabelas, porque faz parte do pipeline da Regressão Logística.

## 6. Algoritmos utilizados e justificativas

Foram escolhidos três algoritmos de famílias diferentes, em ordem crescente de flexibilidade:

- **Árvore de Decisão** (`DecisionTreeClassifier`). Representa o modelo como um conjunto de perguntas sobre os atributos, o que atende ao público (estudantes e analistas de saúde pública), que precisa interpretar o resultado. Não depende de escala e captura interações simples. Seu ponto fraco é a instabilidade: pequenas mudanças nos dados mudam a árvore.
- **Regressão Logística** (`LogisticRegression`). Referência clássica para classificação binária. Os coeficientes padronizados indicam o sentido e o peso de cada fator, e ela testa se a relação entre atributos e alvo é aproximadamente linear.
- **Gradient Boosting** (`HistGradientBoostingClassifier`). Combina muitas árvores pequenas em sequência, cada uma corrigindo os erros da anterior; captura interações e não linearidades que os outros dois não capturam. É rápido com 250 mil linhas e mostra se há ganho de desempenho além dos modelos simples. A contrapartida é a menor interpretabilidade, atenuada pelo uso de importância por permutação.

Não foram testadas redes neurais nem florestas aleatórias: com 12 atributos majoritariamente categóricos, o ganho esperado era pequeno diante do custo de explicação.

## 7. Metodologia de treinamento e avaliação

**Divisão dos dados.** Treino e teste fixos (80/20, estratificado, `random_state=42`), iguais em todas as sprints, de modo que todas as comparações usam exatamente os mesmos 50.736 registros de teste. **O teste não foi usado em nenhuma escolha de atributos, hiperparâmetros ou limiar** (as exceções, as tabelas de ablação da Sprint 3, estão sinalizadas na seção 5 e foram confirmadas por validação cruzada).

**Ajuste de hiperparâmetros (Sprint 4).** Validação cruzada estratificada de 5 partições, apenas no treino, com **PR-AUC** (*average precision*) como métrica de seleção, por ser adequada ao desbalanceamento e independente do limiar. Árvore e Regressão Logística usaram busca em grade; o Gradient Boosting, busca aleatória com 10 combinações.

| Modelo | Melhor configuração | PR-AUC na validação cruzada (padrão → ajustado) |
|---|---|---|
| Árvore de Decisão | critério gini, profundidade máxima 10, mínimo de 100 registros por folha | 0,3106 → 0,3546 (± 0,0089) |
| Regressão Logística | C = 0,01; sem `class_weight` | 0,3716 → 0,3717 (± 0,0089) |
| Gradient Boosting | taxa de aprendizado 0,05; 31 folhas; mínimo de 20 por folha; L2 = 10; 200 iterações | 0,3752 → 0,3756 (± 0,0100) |

**Limiar de decisão.** Os modelos produzem probabilidades; com 9,4% de positivos, o corte de 0,5 não é necessariamente o melhor. O limiar foi escolhido maximizando o F1 em previsões *fora da partição* (validação cruzada dentro do treino): **0,72** na Árvore, **0,19** na Regressão Logística e **0,72** no Gradient Boosting.

**Métricas.** Acurácia, precisão (entre os previstos como positivos, quantos são), recall (entre os positivos reais, quantos foram encontrados), F1 (média harmônica de precisão e recall), ROC AUC e PR-AUC. Para a comparação final, foram acrescentados intervalos de confiança por *bootstrap* pareado (1.000 reamostragens do teste) e uma **curva de ganho** (quantos positivos aparecem ao revisar os x% de maior risco). A análise de erros por subgrupo usa o conjunto de teste.

## 8. Resultados, comparação e discussão

### 8.1. Evolução ao longo das sprints

F1 no conjunto de teste (50.736 registros). Entre parênteses, a sprint em que cada configuração foi obtida:

| Modelo | Sprint 2 (limiar 0,5) | Sprint 3 (pré-processado, 0,5) | Sprint 4 — ajustado, limiar 0,5 | **Sprint 4 — ajustado + limiar (final)** |
|---|---:|---:|---:|---:|
| Árvore de Decisão | 34,72% | 35,47% | 36,12% | **40,88%** |
| Regressão Logística | 37,10% | 37,82% | 19,89%\* | **41,61%** |
| Gradient Boosting | — | 36,87% | 36,95% | **42,23%** |

\* Sem `class_weight`, as probabilidades da Regressão Logística refletem a prevalência real (9,4%) e o corte de 0,5 passa a ser inadequado (recall de 12,3%). Por isso o limiar ótimo é baixo (0,19).

A maior parte do ganho final vem da **escolha do limiar** (de 35–38% para 41–42% de F1), e não de mudar o algoritmo ou ajustar hiperparâmetros.

### 8.2. Comparação final dos modelos

Conjunto de teste, configuração final (ajustada + limiar escolhido no treino):

| Modelo | Limiar | Acurácia | Precisão | Recall | F1 | ROC AUC | PR-AUC |
|---|---:|---:|---:|---:|---:|---:|---:|
| Árvore de Decisão | 0,72 | 85,47% | 33,14% | 53,34% | 40,88% | 83,79% | 34,73% |
| Regressão Logística | 0,19 | 85,64% | 33,72% | 54,30% | 41,61% | 84,61% | 36,11% |
| **Gradient Boosting** | 0,72 | **85,91%** | **34,40%** | **54,68%** | **42,23%** | **84,93%** | **37,14%** |

![Curvas ROC e precisão-recall](resultados_sprint4/fig1_curvas_roc_pr.png)

Matrizes de confusão (linhas = real; colunas = previsto; total de 4.779 positivos e 45.957 negativos no teste):

| Modelo | Verdadeiros negativos | Falsos positivos | Falsos negativos | Verdadeiros positivos |
|---|---:|---:|---:|---:|
| Árvore de Decisão | 40.814 | 5.143 | 2.230 | 2.549 |
| Regressão Logística | 40.857 | 5.100 | 2.184 | 2.595 |
| Gradient Boosting | 40.975 | 4.982 | 2.166 | 2.613 |

![Matrizes de confusão](resultados_sprint4/fig3_matrizes_confusao.png)

**As diferenças são estatisticamente pequenas.** Em 1.000 reamostragens do teste (*bootstrap* pareado), a vantagem do Gradient Boosting sobre a Regressão Logística foi de **+0,63 ponto de F1** (IC 95%: 0,13 a 1,10) e de +1,01 ponto de PR-AUC (0,62 a 1,42); sobre a Árvore, +1,37 ponto de F1 (0,73 a 2,00). Entre a Regressão Logística e a Árvore, a diferença de F1 (+0,74) tem intervalo que inclui o zero (−0,09 a 1,46), embora a de PR-AUC (+1,41) não inclua. Dois cuidados na leitura: (i) esse intervalo mede apenas a variação da amostra de teste, e não a variação do treinamento; (ii) na validação cruzada, a diferença de PR-AUC entre Regressão Logística e Gradient Boosting (0,0039) é menor que o desvio entre partições (cerca de 0,01). A conclusão prudente é que **o Gradient Boosting é o melhor modelo, mas por margem pequena**, e que a Regressão Logística, quase equivalente, tem a vantagem da interpretabilidade.

### 8.3. Dois pontos de operação: capturar casos ou evitar alarmes falsos

O limiar muda o equilíbrio entre os dois tipos de erro:

| Modelo | Limiar 0,5 (padrão da Sprint 3): precisão / recall | Limiar ajustado: precisão / recall |
|---|---:|---:|
| Árvore de Decisão | 23,1% / 76,2% | 33,1% / 53,3% |
| Regressão Logística | 24,8% / 79,4% | 33,7% / 54,3% |
| Gradient Boosting | 23,8% / 81,9% | 34,4% / 54,7% |

Não há limiar melhor em termos absolutos. Se o objetivo é **encontrar o máximo de casos** (triagem ampla, em que um alarme falso custa pouco), o ponto de 0,5 com `class_weight` balanceado encontra cerca de 76–82% dos casos, ao custo de que só uma em quatro pessoas sinalizadas tenha o histórico. Se o objetivo é **reduzir alarmes falsos**, o limiar ajustado sobe a precisão para cerca de 34%, mas perde quase metade dos casos. O limiar deve ser decidido por quem usa o modelo, conforme o custo relativo dos erros.

### 8.4. Priorização por risco: a curva de ganho

Ordenando o conjunto de teste do maior para o menor risco estimado, quantos casos aparecem ao se revisar apenas uma fração da população?

| % da população revisada | Positivos encontrados (Gradient Boosting) | Proporção de positivos no grupo | Lift em relação ao acaso |
|---:|---:|---:|---:|
| 5% | 24,5% | 46,1% | 4,9× |
| 10% | 41,5% | 39,1% | 4,2× |
| 20% | 65,4% | 30,8% | 3,3× |
| 30% | 79,3% | 24,9% | 2,7× |
| 50% | 93,6% | 17,6% | 1,9× |

![Curva de ganho](resultados_sprint5/fig6_curva_de_ganho.png)

Os 20% de maior risco concentram **65% dos casos**, com uma taxa de positivos (30,8%) mais de três vezes a da população (9,4%). Os três modelos têm curvas muito próximas (a Regressão Logística encontra 64,8% e a Árvore, 62,4% nos 20% de topo). Essa é a forma mais útil de usar o modelo: **como ordenador de risco para priorizar ações de prevenção**, e não como classificador sim/não.

### 8.5. Quais fatores os modelos usam

As quatro formas de interpretação (importância na árvore, coeficientes padronizados, importância por permutação e a análise exploratória) apontam para um núcleo comum de fatores, embora a ordem varie:

| Atributo | Gradient Boosting (queda do PR-AUC ao embaralhar) | Regressão Logística (coeficiente padronizado) | Árvore (importância) |
|---|---:|---:|---:|
| Saúde geral (`GenHlth`) | **0,082** | **0,522** | **0,238** |
| Faixa etária (`Age`) | **0,074** | **0,827** | **0,239** |
| AVC (`Stroke`) | **0,047** | 0,223 | 0,027 |
| Sexo masculino (`Sex`) | 0,033 | 0,403 | 0,049 |
| Colesterol alto (`HighChol`) | 0,022 | 0,320 | 0,037 |
| Pressão alta (`HighBP`) | 0,017 | 0,277 | **0,398** |
| Dificuldade para caminhar (`DiffWalk`) | 0,012 | 0,115 | 0,012 |
| Diabetes (`Diabetes_012`) | 0,009 | 0,110 | < 0,001 |
| Tabagismo (`Smoker`) | 0,008 | 0,185 | < 0,001 |
| Renda (`Income`) | 0,003 | −0,125 | < 0,001 |
| Dias de saúde física ruim (`PhysHlth`) | 0,0003 | 0,072 | < 0,001 |
| IMC (`BMI`) | 0,0001 | 0,015 | < 0,001 |

As escalas não são comparáveis entre as colunas; vale a ordem de cada uma. Os números da Regressão Logística e da Árvore vêm da Sprint 3, e os do Gradient Boosting, da Sprint 4.

![Importância por permutação](resultados_sprint4/fig5_importancia_permutacao.png)

Saúde geral percebida, faixa etária, AVC, sexo, colesterol alto e pressão alta formam o núcleo estável. O **IMC** tem importância praticamente nula em todos os modelos, o que contraria a intuição inicial do grupo (e foi o primeiro atributo candidato à remoção na Sprint 3). Isso não significa que o peso seja irrelevante para a saúde cardíaca: o IMC é autorrelatado, tem erros grandes e carrega pouca informação além de pressão alta, colesterol e diabetes, que já estão no modelo.

### 8.6. Casos de sucesso, falhas e limitações dos modelos

Esta análise usa o melhor modelo (Gradient Boosting, limiar 0,72) no conjunto de teste. Código em [`scripts/02_analise_final.py`](scripts/02_analise_final.py); tabelas completas em [`resultados_sprint5/`](resultados_sprint5/).

**Onde o modelo funciona.**

- **Pessoas mais velhas e com a saúde percebida como regular ou ruim.** Entre quem se declara com saúde regular/ruim (`GenHlth` 4–5), o recall é de **78,7%** e a precisão de 36,9%; com 70 anos ou mais, o recall é de **66,1%**. Entre quem teve AVC, o recall chega a **90,9%** e a precisão a 44,2%.
- **Pressão alta, diabetes e sexo masculino.** Com pressão alta, o recall é de 63,8% (contra 27,1% sem pressão alta); com diabetes, de 71,6%; entre homens, de 63,0% (contra 43,6% entre mulheres).
- **Priorização.** Como mostra a curva de ganho, a ordenação por risco concentra os casos (seção 8.4).

**Onde o modelo falha.**

| Subgrupo (teste) | Prevalência | Recall | Precisão | Positivos perdidos |
|---|---:|---:|---:|---:|
| 18–39 anos | 1,1% | **6,1%** | 33,3% | 77 de 82 |
| 40–59 anos | 5,2% | 35,4% | 33,5% | 631 |
| 60–69 anos | 11,6% | 53,0% | 34,9% | 710 |
| 70 anos ou mais | 19,6% | 66,1% | 34,3% | 748 |
| Saúde geral excelente/muito boa (1–2) | 3,8% | **17,8%** | 27,6% | 834 |
| Sem AVC | 8,2% | 47,4% | 31,7% | 2.093 de 2.166 |
| Mulheres | 7,3% | 43,6% | 32,5% | 1.157 |

![Desempenho por faixa etária](resultados_sprint5/fig7_desempenho_por_faixa_etaria.png)

- **Falsos negativos (2.166 casos perdidos).** Têm perfil intermediário entre os acertos e os negativos: idade média (código) de 9,4, contra 10,7 nos verdadeiros positivos e 7,5 nos verdadeiros negativos; saúde geral média de 2,8 (contra 3,8 e 2,3); apenas 3% tiveram AVC (contra 28% nos verdadeiros positivos). São pessoas com o histórico cardíaco, mas **sem os marcadores que o modelo aprendeu**: mais jovens, que se declaram saudáveis e sem AVC. A informação que as distingue **não está na base**.
- **Falsos positivos (4.982 alarmes sem histórico).** São quase idênticos aos verdadeiros positivos (idade 10,7; saúde geral 3,7; 85% com pressão alta; 80% com colesterol alto). Ou seja, o modelo sinaliza pessoas com perfil de **alto risco** que não relataram o evento. Em um uso preventivo, isso não é necessariamente um erro, mas, para o problema de classificação do histórico, é a causa da baixa precisão (cerca de 34%, estável em todas as faixas etárias).
- **O mesmo limiar protege os subgrupos de forma desigual.** A precisão é estável (cerca de 33–35% em todas as idades), mas o recall varia de 6% a 66%. O mesmo limiar, portanto, protege muito mais os grupos de maior prevalência. Mulheres e jovens têm mais casos escapando sem aviso.

**Limitações dos modelos (resumo).** (i) O teto de desempenho parece ser dos **dados**, não do algoritmo: três famílias diferentes chegaram a resultados parecidos (F1 de 41–42% e ROC AUC de 84–85%), e o ajuste fino rendeu pouco; (ii) as variáveis disponíveis são autorrelatadas e grosseiras (faixas etárias, indicadores sim/não); (iii) nenhum modelo foi avaliado em dados de outro ano ou população; (iv) a calibração das probabilidades não foi verificada.

## 9. Em que medida a pergunta inicial foi respondida

**Parte 1: quais fatores estão relacionados ao desfecho? Respondida, com ressalvas.** A análise exploratória e as três técnicas de interpretação convergem: **idade, saúde geral percebida, AVC, sexo masculino, colesterol alto, pressão alta e dificuldade para caminhar** estão fortemente associados ao histórico de doença cardíaca ou infarto; diabetes e tabagismo têm associação menor; renda tem associação inversa; IMC e atividade física acrescentam pouco quando os demais fatores são considerados. Os fatores identificados coincidem com os fatores de risco cardiovascular conhecidos, o que dá credibilidade ao resultado. As ressalvas são:

1. **Associação não é causalidade.** O trabalho não tem desenho para inferir causa e efeito.
2. **Possível causalidade reversa.** A saúde geral percebida, a dificuldade para caminhar e os dias de saúde física ruim podem ser *consequência* do problema cardíaco, e não apenas fatores de risco. Como a base é um corte transversal, não é possível separar as duas direções.
3. **O desfecho é um histórico relatado**, e não um evento futuro. Os modelos reconhecem o perfil de quem já relata o problema; não preveem quem o terá.

**Parte 2: com que qualidade um modelo identifica esses casos? Respondida: com qualidade moderada.** Os modelos ordenam bem o risco (ROC AUC de 0,84–0,85; os 20% de maior risco concentram 65% dos casos), mas classificam de forma limitada: 34% de precisão e 55% de recall no ponto de melhor F1. Eles servem para **priorizar e explorar**, não para decidir caso a caso.

## 10. Conclusões, limitações e trabalhos futuros

### 10.1. Conclusões

1. **O processo de Ciência de Dados respondeu à pergunta orientada a dados**: da exploração (taxas de 3 a 5 vezes maiores entre pessoas com pressão alta, colesterol alto ou AVC, e de dezenas de vezes entre a faixa etária mais jovem e a mais velha), passando pela preparação (12 atributos justificados, sem vazamento) e modelagem (três algoritmos ajustados por validação cruzada), à interpretação convergente dos fatores associados.
2. **Principais conhecimentos extraídos dos dados.** Saúde geral percebida, idade, AVC, sexo, colesterol e pressão alta explicam a maior parte do que os modelos conseguem identificar. Fatores de estilo de vida (frutas, vegetais, álcool, atividade física) e o IMC acrescentam pouco quando combinados com os demais.
3. **Comparação dos modelos.** O Gradient Boosting foi o melhor (F1 de 42,2%; PR-AUC de 37,1%), mas a vantagem sobre a Regressão Logística é de apenas 0,6 ponto de F1. Como a Regressão Logística é quase equivalente e **muito mais interpretável**, ela é a escolha razoável quando a explicação importa; o Gradient Boosting, quando se quer o melhor desempenho.
4. **O limiar de decisão pesa mais que o algoritmo.** Mudar o corte elevou o F1 em 4 a 5 pontos (ao custo de 23 a 27 pontos de recall); trocar de algoritmo mudou o F1 em cerca de 1,4 ponto no máximo. A escolha do ponto de operação deve ser feita pelo usuário final, conforme o custo dos erros.
5. **Lição metodológica.** Boa parte dos ganhos aparentes em um único teste não se confirmou na validação cruzada (por exemplo, o ganho da árvore na Sprint 3). Avaliar sempre com mais de uma estratégia evitou conclusões exageradas.

### 10.2. Limitações

- **Dados autorrelatados, de corte transversal, de um único ano (2015) e de um único país.** Sujeitos a erro de memória, viés de resposta e causalidade reversa. Resultados não se generalizam automaticamente para outras populações.
- **Desbalanceamento (9,42%)** e **duplicatas mantidas** (9,42% das linhas): perfis idênticos podem aparecer no treino e no teste ao mesmo tempo. Um teste de sensibilidade (removendo as duplicatas antes da divisão) manteve a vantagem da Regressão Logística sobre a árvore, mas reduziu o ROC AUC de 84,6% para 83,5%.
- **Informação limitada.** Os 12 atributos não distinguem bem os casos em pessoas jovens ou que se declaram saudáveis; o recall nesses grupos é muito baixo.
- **Avaliação com uma única divisão treino/teste** na comparação final. A validação cruzada foi usada no ajuste, e o *bootstrap* mede só a variação da amostra de teste.
- **Busca de hiperparâmetros limitada** (10 combinações para o Gradient Boosting) e limiar escolhido por F1, que supõe o mesmo custo para os dois tipos de erro.
- **Sem análise de calibração das probabilidades e sem análise de equidade detalhada** (apenas por sexo e faixa etária).
- **Uso acadêmico.** Os modelos não têm finalidade diagnóstica nem clínica.

### 10.3. Trabalhos futuros

- Testar outros algoritmos (floresta aleatória, XGBoost/LightGBM, modelos com regularização distinta) e ampliar a busca de hiperparâmetros.
- Fixar o limiar a partir de uma **meta de recall mínimo** ou de uma matriz de custos definida com especialistas em saúde, e verificar a calibração das probabilidades (por exemplo, com curvas de calibração).
- Explicar os modelos com valores de Shapley (SHAP) para quantificar o efeito de cada fator em cada previsão.
- Validar em outros anos do BRFSS (após confirmar a compatibilidade das variáveis) e, se possível, usar os pesos amostrais da pesquisa, que não estão nesta versão da base.
- Incluir variáveis mais ricas (idade exata, medidas clínicas, histórico familiar) e, idealmente, dados longitudinais, para tratar a causalidade reversa.
- Investigar o desempenho por grupo (idade, sexo, renda) para avaliar a equidade do modelo e buscar estratégias específicas para os jovens, em que o recall é muito baixo.

## 11. Reprodutibilidade e organização do repositório

O passo a passo completo para executar os experimentos está no [`README.md`](README.md). Em resumo:

```bash
pip install -r requirements.txt
python scripts/01_preparar_dados.py      # gera dados/preprocessados/
python scripts/02_analise_final.py       # gera resultados_sprint5/
```

O ajuste de hiperparâmetros (Sprint 4) está no notebook [`Sprint_4_grupo3.ipynb`](Sprint_4_grupo3.ipynb), desenhado para o Google Colab (leva alguns minutos). O script `02_analise_final.py` reproduz os resultados finais a partir dos hiperparâmetros e limiares salvos em `resultados_sprint4/configuracao_final.json`, e confere o resultado contra a tabela da Sprint 4 (as métricas batem exatamente).

| Pasta / arquivo | Conteúdo |
|---|---|
| `dados/` | Bases originais (BRFSS 2015) e `preprocessados/` (treino e teste transformados) |
| `resultados_sprint2_3/` | Sprints 2 e 3: figuras, tabelas e `preprocessamento_sprint3.py` |
| `Sprint_4_grupo3.ipynb`, `resultados_sprint4/` | Sprint 4: notebook, modelos ajustados, tabelas e figuras |
| `scripts/`, `resultados_sprint5/` | Sprint 5: scripts de reprodução, tabelas e figuras da análise final |
| `docs/relatorios_parciais/` | Relatório parcial das Sprints 2 e 3 (`report.md` e `.pdf`) e documentação da Sprint 4 |
| `relatorio_final.md` / `.pdf` | Este relatório |

## 12. Referências

- TÉBOUL, Alex. *Diabetes Health Indicators Dataset*. Kaggle. Disponível em: <https://www.kaggle.com/datasets/alexteboul/diabetes-health-indicators-dataset>.
- CENTERS FOR DISEASE CONTROL AND PREVENTION (CDC). *Behavioral Risk Factor Surveillance System (BRFSS)*, 2015. Disponível em: <https://www.cdc.gov/brfss/>.
- PEDREGOSA, F. et al. Scikit-learn: Machine Learning in Python. *Journal of Machine Learning Research*, v. 12, p. 2825–2830, 2011. Documentação em: <https://scikit-learn.org/stable/>.
