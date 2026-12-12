# Fatores relacionados a problemas cardiovasculares

**Flavio Caetano Costa**\
**Joao Vitor Avelar Marçal**\
**Lucas Albuquerque Ramos Moreira e Matos**\
**Gabriel de Castro Sodre**



---



Professores:

**Prof. Gabriel Barbosa da Fonseca**



---



*Curso de Ciência de Dados, Unidade Praça da Liberdade*

*Instituto de Informática e Ciências Exatas – Pontifícia Universidade Católica de Minas Gerais (PUC Minas), Belo Horizonte – MG – Brasil*



---



**Resumo.** Este trabalho propõe analisar dados de saúde com foco em problemas cardiovasculares. Será utilizada a base Diabetes Health Indicators Dataset, disponível no Kaggle. Apesar de a base ter foco original em diabetes, ela contém dados sobre doença cardíaca, pressão alta, colesterol, tabagismo, atividade física e outras características de saúde. O projeto buscará observar quais dessas características aparecem relacionadas à ocorrência de doença cardíaca ou ataque cardíaco.*



---



## Introdução

### Contextualização

Doenças cardiovasculares são um problema importante de saúde e podem estar relacionadas a diferentes condições e hábitos de vida. Bases de dados de saúde permitem observar essas relações a partir de informações coletadas de muitas pessoas.

Neste trabalho, será utilizada uma base que contém indicadores de saúde, hábitos e características demográficas. O foco do grupo não será o diabetes, mas a presença de doença cardíaca ou ataque cardíaco registrada na base.

### Problema

O problema investigado é identificar quais características presentes na base aparecem com maior frequência entre pessoas que relatam doença cardíaca ou ataque cardíaco.

**Pergunta principal:** quais fatores de saúde, hábitos de vida e características dos participantes estão relacionados à ocorrência de doença cardíaca ou ataque cardíaco na base analisada?

### Objetivo geral

Analisar os dados da base para identificar relações entre a ocorrência de doença cardíaca ou ataque cardíaco e outras características dos participantes.

#### Objetivos específicos

- Verificar a ocorrência de doença cardíaca ou ataque cardíaco na base.
- Comparar essa ocorrência com variáveis como pressão alta, colesterol, tabagismo, IMC, atividade física e idade.

### Justificativas

O tema foi escolhido por sua relevância para a saúde e por permitir aplicar conhecimentos de Ciência de Dados a um problema real. A base reúne em um mesmo conjunto informações relacionadas à saúde cardiovascular e a diferentes características dos participantes, permitindo investigar o problema proposto.

### Escopo inicial

O projeto irá analisar apenas as informações disponíveis na base escolhida, com foco na variável `HeartDiseaseorAttack` e em sua relação com outros indicadores de saúde e hábitos de vida.

Não serão realizados diagnósticos médicos, recomendações de tratamento ou conclusões de causa e efeito. O diabetes também não será o foco principal do trabalho.



---



## Base de dados

Será utilizado o **Diabetes Health Indicators Dataset**, disponível no Kaggle:

[https://www.kaggle.com/datasets/alexteboul/diabetes-health-indicators-dataset](https://www.kaggle.com/datasets/alexteboul/diabetes-health-indicators-dataset)

A base é formada por dados do BRFSS 2015 e possui informações sobre saúde, hábitos de vida e características demográficas. O arquivo `diabetes_012_health_indicators_BRFSS2015.csv` possui 253.680 registros e 22 colunas.

Para este projeto, a principal variável será `HeartDiseaseorAttack`, que informa se o participante relatou doença cardíaca coronariana ou ataque cardíaco. Entre as demais variáveis disponíveis estão pressão alta (`HighBP`), colesterol alto (`HighChol`), IMC (`BMI`), tabagismo (`Smoker`), AVC (`Stroke`), atividade física (`PhysActivity`), saúde geral (`GenHlth`), idade (`Age`), sexo (`Sex`), escolaridade (`Education`) e renda (`Income`).

A base é adequada ao projeto porque contém diretamente a informação sobre doença cardíaca ou ataque cardíaco e também vários fatores que podem ser comparados com essa variável.



### Público alvo

O público principal é formado por estudantes e docentes de cursos de Ciência de Dados, Inteligência Artificial, Estatística e áreas afins, especialmente aqueles em fases iniciais de formação. Esses usuários possuem conhecimento básico a intermediário em programação, estatística descritiva e conceitos introdutórios de aprendizado de máquina. Sua relação com a tecnologia é predominantemente prática e acadêmica: utilizam notebooks (Jupyter/Colab), bibliotecas de Python (pandas, scikit-learn etc.) e ferramentas de visualização. Hierarquicamente, os estudantes ocupam o papel de aprendizes, enquanto os professores atuam como orientadores e avaliadores.

Um segundo grupo relevante é composto por profissionais e pesquisadores de saúde pública e epidemiologia que trabalham com indicadores populacionais. Esses usuários geralmente têm conhecimento sólido em saúde, mas nível variável de familiaridade com modelos preditivos e ciência de dados. Utilizam os resultados de forma exploratória para observar padrões e relações entre variáveis (pressão alta, colesterol, tabagismo, IMC, atividade física, idade etc.), sem pretensão de aplicação clínica individual.

Por fim, há um público secundário formado por **gestores e interessados em políticas de prevenção** (secretarias de saúde, organizações de promoção da saúde e estudantes de áreas relacionadas à saúde). Esses perfis tendem a ter menor conhecimento técnico em modelagem, valorizando mais a clareza das visualizações e a interpretação dos fatores associados ao risco cardiovascular.

O modelo não se destina a pacientes ou ao público leigo para autodiagnóstico. Sua finalidade é acadêmica e exploratória, alinhada às limitações explicitadas no escopo do trabalho (não realizar diagnósticos médicos, recomendações de tratamento ou conclusões de causa e efeito).

### Personas



Persona 1 – Ana, estudante de Ciência de Dados (1º semestre)**  

\- Idade: 20 anos  

\- Conhecimentos prévios: noções básicas de Python, estatística descritiva e visualização de dados; primeiro contato com modelos preditivos.  

\- Relação com tecnologia: alta (usa notebook diariamente, busca tutoriais e experimenta bibliotecas).  

\- Necessidades: entender o fluxo completo de um projeto de ciência de dados (exploração → modelagem → avaliação) e visualizar de forma clara quais variáveis mais se relacionam com a ocorrência de doença cardíaca.  

\- Frustrações: dificuldade em interpretar métricas de modelos e em comunicar resultados de forma não técnica.



Persona 2 – Prof. Carlos, orientador/avaliador do curso**  

\- Idade: 42 anos  

\- Conhecimentos prévios: sólido em ciência de dados, estatística e metodologia científica.  

\- Relação com tecnologia: alta e crítica (avalia rigor metodológico, qualidade do código e limitações do modelo).  

\- Necessidades: verificar se o estudante compreendeu o problema, aplicou corretamente as técnicas e respeitou o escopo (sem extrapolação médica).  

\- Hierarquia: superior acadêmico; responsável pela avaliação e feedback.



Persona 3 – Dra. Mariana, analista de saúde pública**  

\- Idade: 35 anos  

\- Conhecimentos prévios: formação em saúde coletiva/epidemiologia; conhecimento intermediário de indicadores e bases como o BRFSS.  

\- Relação com tecnologia: moderada (usa dashboards e relatórios prontos; menos familiaridade com código e algoritmos).  

\- Necessidades: identificar padrões populacionais relacionados a fatores de risco cardiovascular de forma rápida e visual, para apoiar discussões de políticas preventivas.  

\- Frustrações: modelos “caixa-preta” sem interpretação clara das variáveis.



Persona 4 – Ricardo, gestor de programa de prevenção**  

\- Idade: 48 anos  

\- Conhecimentos prévios: gestão em saúde; pouco contato com modelagem preditiva.  

\- Relação com tecnologia: baixa a moderada (prefere interfaces simples e resumos executivos).  

\- Necessidades: compreender quais fatores aparecem mais associados ao risco cardiovascular na população analisada, para priorizar ações educativas.  

\- Hierarquia: tomador de decisão intermediário.

Mapa de stakeholders

                    [Professores / Coordenação do Curso]

                              │

                              │ (orientação e avaliação)

                              ▼

        [Estudantes de Ciência de Dados e IA] ←─── público principal

                              │

                              │ (compartilhamento de resultados)

                              ▼

        [Pesquisadores e profissionais de Saúde Pública]

                              │

                              │ (uso exploratório)

                              ▼

        [Gestores de programas de prevenção e promoção da saúde]

                              │

                              │ (interesse secundário)

                              ▼

                    [Comunidade acadêmica ampliada]



## Análise exploratória dos dados

## 1.Dicionário de dados

## 1.1. Base de dados principal

**Nome:** Diabetes Health Indicators Dataset — BRFSS 2015

**Fonte:** Kaggle. Disponível em: [https://www.kaggle.com/datasets/alexteboul/diabetes-health-indicators-dataset](https://www.kaggle.com/datasets/alexteboul/diabetes-health-indicators-dataset)

A base de dados principal contém informações sobre a saúde, os hábitos de vida e as características demográficas de adultos dos Estados Unidos. Os dados são provenientes da pesquisa BRFSS de 2015 e permitem investigar possíveis relações entre indicadores de saúde e o histórico relatado de doença coronariana ou infarto. O arquivo escolhido contém 253.680 registros e 22 atributos.

### 1.1.1. Dicionário de dados da base principal

| **Atributo**         | **Significado**                                                               | **Tipo de dado**   |
| -------------------- | ----------------------------------------------------------------------------- | ------------------ |
| Diabetes_012         | Classificação da condição de diabetes: sem diabetes, pré-diabetes ou diabetes | Categórico ordinal |
| HighBP               | Indica presença de pressão alta                                               | Categórico binário |
| HighChol             | Indica presença de colesterol alto                                            | Categórico binário |
| CholCheck            | Indica se realizou exame de colesterol nos últimos cinco anos                 | Categórico binário |
| BMI                  | Índice de Massa Corporal (IMC)                                                | Inteiro            |
| Smoker               | Indica se fumou pelo menos 100 cigarros ao longo da vida                      | Categórico binário |
| Stroke               | Indica histórico de acidente vascular cerebral (AVC)                          | Categórico binário |
| HeartDiseaseorAttack | Indica histórico de doença coronariana ou infarto                             | Categórico binário |
| PhysActivity         | Indica prática de atividade física fora do trabalho nos últimos 30 dias       | Categórico binário |
| Fruits               | Indica consumo de frutas uma ou mais vezes por dia                            | Categórico binário |
| Veggies              | Indica consumo de vegetais uma ou mais vezes por dia                          | Categórico binário |
| HvyAlcoholConsump    | Indica consumo elevado de álcool conforme o critério da pesquisa              | Categórico binário |
| AnyHealthcare        | Indica se possui algum tipo de cobertura de saúde                             | Categórico binário |
| NoDocbcCost          | Indica se deixou de consultar um médico por causa do custo                    | Categórico binário |
| GenHlth              | Percepção geral da própria saúde                                              | Categórico ordinal |
| MentHlth             | Número de dias com problemas de saúde mental nos últimos 30 dias              | Inteiro            |
| PhysHlth             | Número de dias com problemas de saúde física nos últimos 30 dias              | Inteiro            |
| DiffWalk             | Indica dificuldade para caminhar ou subir escadas                             | Categórico binário |
| Sex                  | Sexo registrado na pesquisa                                                   | Categórico nominal |
| Age                  | Faixa etária codificada numericamente                                         | Categórico ordinal |
| Education            | Nível de escolaridade                                                         | Categórico ordinal |
| Income               | Faixa de renda familiar anual                                                 | Categórico ordinal |

### Delimitacao do trabalho

Embora o planejamento inicial mencionasse uma segunda base do BRFSS 2021, **nesta análise utilizamos somente a base principal de 2015**, para manter os experimentos simples e reproduziveis. O diabetes não e a variável prevista; o alvo e o histórico relatado de doença cardíaca coronariana ou infarto (`HeartDiseaseorAttack`).

## Descrição dos dados e análise exploratoria

A base principal deste trabalho e o arquivo `diabetes_012_health_indicators_BRFSS2015.csv`, que reune respostas da pesquisa BRFSS 2015. Foram carregados **253.680 registros** e **22 colunas** no arquivo original. Para este estudo, foram selecionados 11 fatores explicativos e uma variável-alvo. A variável-alvo foi `HeartDiseaseorAttack`, referente ao histórico relatado de doença cardíaca coronariana ou ataque cardiaco.

### Distribuição da variável principal

Foram identificados **23.893 registros (9,42%)** com histórico relatado e **229.787 (90,58%)** sem esse histórico.

![Grafico de frequencia da variavel principal](../../resultados_sprint2_3/figuras/01_distribuicao_alvo.png)

**Interpretacao:** a quantidade de respostas negativas e muito maior do que a de positivas. Por isso, acertar a maioria dos registros não e suficiente para considerar um modelo bom: também e importante observar quantos casos positivos ele encontra.

### Estatisticas do índice de massa corporal

| Medida | IMC |
|---|---:|
| Média | 28,38 |
| Mediana | 27,00 |
| Desvio padrão | 6,61 |
| Mínimo | 12 |
| Primeiro quartil (Q1) | 24,00 |
| Terceiro quartil (Q3) | 31,00 |
| Máximo | 98 |

![Histograma IMC](../../resultados_sprint2_3/figuras/02_histograma_imc.png)

**Interpretacao:** o histograma apresenta a concentracao de valores de IMC e permite observar os extremos presentes na base, sem afirmar que o IMC causa qualquer doença.

### Faixa etária e histórico cardiovascular

![Percentual por categoria de idade](../../resultados_sprint2_3/figuras/03_idade_porcentagem.png)

**Interpretacao:** as categorias de idade não são idades exatas, mas faixas ordenadas. Na base examinada, a menor proporção apareceu na categoria **1** e a maior na categoria **13**. Isso indica uma diferenca nas frequências relatadas entre faixas etárias, sem estabelecer causalidade.

### Comparação de indicadores de saúde

![Comparacao por indicador](../../resultados_sprint2_3/figuras/04_comparacao_fatores.png)

Por exemplo, entre pessoas com pressao alta relatada, **16,47%** apresentam o histórico cardiovascular, contra **4,12%** entre pessoas sem pressao alta relatada. Para colesterol alto, essas porcentagens foram **15,57%** e **4,89%**, respectivamente.

**Interpretacao:** os percentuais diferem entre os grupos analisados, indicando associações na amostra. Eles não comprovam que uma caracteristica provoca a outra; podem existir fatores como idade e outras condicoes que influenciam os resultados.

## Preparação dos dados

Foram selecionadas as 11 variáveis explicativas previamente definidas pelo grupo: `HighBP`, `HighChol`, `BMI`, `Smoker`, `Stroke`, `PhysActivity`, `GenHlth`, `Age`, `Sex`, `Education` e `Income`. A variável a prever e `HeartDiseaseorAttack` (0 = não; 1 = sim).

**Valores faltantes:** o programa verificou 0 células vazias nas 12 colunas selecionadas. Caso existam valores faltantes nos fatores, o treinamento substitui esses valores pela mediana calculada **apenas com o conjunto de treino**, evitando utilizar informações do teste. Não houve preenchimento manual.

**Linhas repetidas:** foram encontradas 23.899 linhas inteiramente identicas no arquivo completo. Como se trata de respostas anônimas, sem identificador individual, linhas identicas podem representar participantes diferentes. Por esse motivo, **não removemos automaticamente** as repeticoes.

**IMC e demais valores:** o IMC foi mantido como variável numérica. Não excluimos valores altos apenas por serem incomuns. As variáveis de resposta binaria (0 e 1) e categorias ordinais foram mantidas com seus codigos numericos. Para a Regressão Logística aplicamos padronização dos fatores usando somente os dados de treino.

O total de observações permaneceu em **253.680** para os experimentos, desde que a variável-alvo estivesse preenchida e valida.

## Indução de modelos

Nesta etapa, foi realizado um experimento simples de **classificação binaria**: prever se a pessoa informou histórico de doença cardíaca coronariana ou ataque cardiaco (`HeartDiseaseorAttack` = 1), com base nas 11 características selecionadas.

Os dados foram divididos em **80% para treinamento (202.944 registros)** e **20% para teste (50.736 registros)**, com `random_state=42` para permitir repetição da experiencia. Utilizamos divisao **estratificada**, que preserva aproximadamente a proporção de pessoas com histórico positivo nos dois conjuntos. Os dois modelos usam exatamente os mesmos conjuntos, possibilitando uma comparação justa.

Trecho de codigo responsável pela divisao:

```python
X_treino, X_teste, y_treino, y_teste = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)
```

### Modelo 1 - Árvore de Decisao

Escolhemos a **Árvore de Decisao** porque seu funcionamento e intuitivo: o algoritmo divide os registros de acordo com perguntas sobre as características, formando caminhos de decisão.

Parametros adotados: `max_depth=5` (até cinco niveis), `min_samples_leaf=200` (no minimo 200 registros por folha), `class_weight='balanced'` (compensacao do desbalanceamento entre classes) e `random_state=42`. Foi usada a implementacao `DecisionTreeClassifier` da biblioteca `scikit-learn`.

```python
arvore = DecisionTreeClassifier(
    max_depth=5,
    min_samples_leaf=200,
    class_weight="balanced",
    random_state=42
)
arvore.fit(X_treino, y_treino)
previsoes = arvore.predict(X_teste)
```

O codigo entregue inclui a etapa de tratamento de valores ausentes em um `Pipeline`, antes da árvore. Não foi feita validação cruzada nesta versao: o grupo utilizou uma separação única treino/teste por simplicidade.

### Modelo 2 - Regressão Logística

Escolhemos a **Regressão Logística** porque e um algoritmo comum e relativamente simples para problemas com apenas duas classes (sim/não). Ele calcula uma probabilidade estimada a partir das variáveis fornecidas.

Parametros: `max_iter=1000`, `class_weight='balanced'`, `random_state=42`, alem de **padronização** por `StandardScaler`. A padronização e ajustada somente no treinamento.

```python
logistica = LogisticRegression(
    max_iter=1000,
    class_weight="balanced",
    random_state=42
)
# O codigo completo usa um Pipeline com mediana e StandardScaler.
```

A regressao logística foi utilizada como **segundo método de comparação**, sem finalidade de diagnóstico médico.

## Resultados obtidos

Para avaliar os modelos, utilizamos: **acurácia** (percentual geral de acertos), **precisão** (entre os previstos como positivos, quantos realmente eram positivos), **recall ou revocação** (entre os realmente positivos, quantos o modelo identificou) e **F1** (medida que combina precisão e recall).

| Modelo | Acurácia | Precisão | Recall | F1 |
|---|---:|---:|---:|---:|
| Árvore de Decisao | 71,94% | 22,23% | 79,22% | 34,72% |
| Regressão Logística | 74,81% | 24,26% | 78,89% | 37,10% |

Como referencia, um classificador que previsse **sempre 'Não'** alcancaria aproximadamente **90,58% de acurácia** no conjunto de teste, mas teria **recall igual a zero** para os casos positivos. Por isso, não usamos a acurácia isoladamente para decidir qual método e mais util.

### Resultados do Modelo 1 - Árvore de Decisao

Matriz de confusao (linhas representam os valores reais; colunas, os valores previstos):

| Situacao real / Prevista | Não (0) | Sim (1) |
|---|---:|---:|
| Não (0) | 32715 | 13242 |
| Sim (1) | 993 | 3786 |

![Matriz de confusao da Arvore](../../resultados_sprint2_3/figuras/05_matriz_arvore.png)

A árvore obteve **71,94% de acurácia**, **22,23% de precisão**, **79,22% de recall** e **34,72% de F1**. Sua matriz de confusao mostra os acertos e erros em cada classe, inclusive os positivos não identificados.

#### Interpretacao do Modelo 1

As cinco variáveis de maior importância no funcionamento da árvore foram: **Pressao alta** (0,399), **Faixa etária** (0,239), **Saúde geral** (0,238), **Sexo** (0,049), **Colesterol alto** (0,040). Essa medida representa quanto cada atributo participou das decisões do modelo. Importancia no algoritmo não e prova de relação de causa e efeito.

![Importancia das variaveis da arvore](../../resultados_sprint2_3/figuras/07_importancia_arvore.png)

### Resultados do Modelo 2 - Regressão Logística

Matriz de confusao:

| Situacao real / Prevista | Não (0) | Sim (1) |
|---|---:|---:|
| Não (0) | 34184 | 11773 |
| Sim (1) | 1009 | 3770 |

![Matriz de confusao da Regressao](../../resultados_sprint2_3/figuras/06_matriz_regressao_logistica.png)

A regressao logística obteve **74,81% de acurácia**, **24,26% de precisão**, **78,89% de recall** e **37,10% de F1**.

#### Interpretacao do Modelo 2

Os maiores coeficientes em valor absoluto, apos a padronização, foram: **Faixa etária** (0,850), **Saúde geral** (0,633), **Sexo** (0,392), **Colesterol alto** (0,330), **Pressao alta** (0,293). Coeficientes positivos aumentam a probabilidade prevista pelo modelo; coeficientes negativos reduzem essa estimativa, mantendo as outras variáveis constantes no modelo. Isso **não permite afirmar causalidade**.

![Coeficientes da Regressao Logistica](../../resultados_sprint2_3/figuras/08_coeficientes_logistica.png)

### Análise comparativa dos modelos

O resultado dos testes mostrou que **Regressão Logística obteve o maior F1 entre os dois modelos**, considerando esse indicador isoladamente. A **Árvore de Decisao** e mais fácil de acompanhar como um conjunto de perguntas, enquanto a **Regressão Logística** combina numericamente todas as variáveis para produzir a estimativa.

Na escolha de um modelo para este conjunto de dados, o **recall** merece atencao, pois indica quantos casos positivos foram identificados. Por outro lado, um recall mais alto pode aumentar os falsos positivos, o que reduz a precisão. As métricas devem ser analisadas em conjunto.

A avaliação foi feita em **um único conjunto de teste**; não foi utilizada validação cruzada nem ajuste avancado de parâmetros, o que limita a generalização da comparação. A caracteristica desbalanceada dos dados e outra limitacao relevante.

### Distribuição do modelo (opcional)

Não foi criado um aplicativo ou pacote de distribuição dos modelos, pois esta etapa e opcional no roteiro e o foco do trabalho e academico. Os codigos-fonte permitem repetir os experimentos.

---

## Sprint 3 — Pré-processamento dos dados

Nesta etapa o grupo avaliou a qualidade da base BRFSS 2015 e decidiu, técnica por técnica, o que era necessário aplicar antes das próximas etapas. Nem todas as técnicas foram aplicadas: cada decisão abaixo é justificada com números calculados sobre a base. Todo o procedimento está no script `preprocessamento_sprint3.py` (entrada: `diabetes_012_health_indicators_BRFSS2015.csv`), que gera as tabelas `sprint3_*.csv` e as figuras `figuras/s3_*.png` citadas aqui.

**Regra metodológica.** Todas as transformações aprendem seus parâmetros (medianas, percentis, médias e desvios) **somente com o conjunto de treino**, dentro de um `Pipeline` do scikit-learn, e só depois são aplicadas ao teste. Usamos exatamente o mesmo split da Sprint 2 (80/20, estratificado, `random_state=42`; 202.944 registros de treino e 50.736 de teste). Como verificação, o experimento sem nenhum tratamento reproduz exatamente os resultados da Sprint 2 (Árvore: F1 34,72%; Regressão Logística: F1 37,10%).

### 1. Problemas identificados na base de dados

| # | Verificação | Resultado | Gravidade |
|---|---|---|---|
| 1 | Valores ausentes | **0** células vazias nas 22 colunas | Nenhum problema |
| 2 | Códigos inválidos ou fora do domínio | Nenhum. Binárias só têm 0/1; `GenHlth` 1–5; `Age` 1–13; `Education` 1–6; `Income` 1–8; `MentHlth` e `PhysHlth` 0–30; `Diabetes_012` 0/1/2. Nenhum valor decimal | Nenhum problema |
| 3 | Valores atípicos no IMC | Máximo de 98; 3,88% do treino fora dos limites do IQR [13,5; 41,5]; 466 registros (0,23%) com IMC > 70 | **Relevante** |
| 4 | Assimetria e excesso de zeros em `PhysHlth` e `MentHlth` | Mediana 0; 63,1% e 69,3% de zeros; 7,6% e 4,8% de respostas iguais a 30; assimetria 2,21 e 2,72 | Moderada |
| 5 | Atributos de pouca utilidade ou redundantes | 4 dos 11 atributos usados na Sprint 2 (`BMI`, `Education`, `Sex`, `PhysActivity`) têm informação mútua ≤ 0,005 com o alvo; 4 (`BMI`, `PhysActivity`, `Education`, `Income`) tiveram importância zero na árvore; `Education` e `Income` têm correlação de 0,45 | Moderada |
| 6 | Atributos potencialmente úteis que ficaram de fora | `DiffWalk`, `PhysHlth` e `Diabetes_012` têm informação mútua comparável à de `Stroke` e `HighChol`, mas não estavam entre os 11 atributos | Moderada |
| 7 | Linhas duplicadas | 23.899 linhas (9,42%) | Atenção (ver decisão) |
| 8 | Escalas diferentes entre atributos | IMC (12–98) convive com binárias (0/1), `Age` (1–13) e `PhysHlth` (0–30) | Relevante só para a Regressão Logística |
| 9 | Desbalanceamento do alvo | 9,42% de positivos | Já tratado na Sprint 2 com `class_weight='balanced'` |

#### 1.1. Valores atípicos no IMC

Na Sprint 2 o IMC foi mantido sem tratamento. Ao examinar a cauda com mais cuidado, observamos:

| Critério (conjunto de treino) | Registros | % do treino | % com histórico cardíaco |
|---|---:|---:|---:|
| Fora de [Q1 − 1,5·IQR; Q3 + 1,5·IQR] = [13,5; 41,5] | 7.881 | 3,88% | 12,30% |
| Abaixo do percentil 1 (< 18) | 1.082 | 0,53% | 13,68% |
| Acima do percentil 99 (> 50) | 1.740 | 0,86% | 11,67% |
| IMC > 60 | 641 | 0,32% | 8,89% |
| IMC > 70 | 466 | 0,23% | 6,65% |
| IMC < 15 | 55 | 0,03% | 16,36% |
| Demais registros (entre p1 e p99) | 200.122 | 98,61% | 9,38% |

![Valores atípicos do IMC](../../resultados_sprint2_3/figuras/s3_01_outliers_imc.png)

**Análise.** O critério do IQR classifica 3,88% dos registros como atípicos, mas a maioria deles é um IMC alto plausível (entre 42 e 50), cuja taxa de histórico cardíaco (12,30%) é maior que a dos demais (9,38%): descartá-los seria perder informação real. Já os valores acima de 60 formam, no histograma em escala logarítmica, uma cauda separada com um "degrau" entre 70 e 90, e sua taxa de histórico cardíaco (6,65% acima de 70) fica **abaixo** da média, o que é coerente com erros de autorrelato de altura ou peso, e não com pessoas realmente muito mais doentes. Não é possível provar isso com os dados disponíveis; por isso a abordagem adotada é limitar a influência desses valores, e não apagar os registros.

#### 1.2. `PhysHlth` e `MentHlth`

São contagens de dias (0 a 30), portanto **não há valores impossíveis**: o 30 é o teto natural da pergunta, e não um outlier. O problema é a distribuição: a maioria responde 0 e há um segundo pico em 30. A taxa de histórico cardíaco cresce com os dias de saúde física ruim: 6,6% (0 dias), 10,1% (1–13), 19,0% (14–29) e 24,2% (30 dias).

![Assimetria de PhysHlth](../../resultados_sprint2_3/figuras/s3_02_assimetria_physhlth.png)

#### 1.3. Duplicatas

Como a base tem apenas variáveis categóricas e poucos valores possíveis, perfis iguais são esperados. As 23.899 linhas repetidas são quase todas de pessoas **sem** histórico cardíaco: a taxa de positivos entre as linhas que seriam removidas é de apenas **0,74%**. Remover as duplicatas elevaria a prevalência do alvo de 9,42% para 10,32%, ou seja, alteraria artificialmente a população estudada.

### 2. Técnicas aplicadas e justificativas

| Técnica | Aplicada? | Decisão e justificativa |
|---|---|---|
| Tratamento de valores ausentes | **Não necessário** | Não há ausentes. Mantivemos o `SimpleImputer(strategy='median')` no início do pipeline apenas como proteção para dados futuros; ele não altera nada nesta base. |
| Remoção de registros | **Não** | Nenhuma linha foi excluída (253.680 registros mantidos). Os atípicos de IMC foram limitados, e não removidos, e as duplicatas foram mantidas (ver abaixo). |
| Tratamento de outliers | **Sim: IMC** | Winsorização do IMC entre os percentis 1 e 99 do treino (18 e 50): valores abaixo de 18 viram 18 e acima de 50 viram 50. Reduz a influência dos valores > 60 sem perder linhas e sem descartar o sinal dos IMC altos plausíveis. `PhysHlth`, `MentHlth` e as ordinais não têm outliers (domínio fixo). |
| Duplicatas | **Mantidas** | Mesma decisão da Sprint 2. São respostas anônimas, concentradas em perfis saudáveis (0,74% de positivos); removê-las distorceria a prevalência. Fizemos um teste de sensibilidade (seção 3.4). |
| Codificação de variáveis categóricas | **Não necessária** | Todas as variáveis já estão em código numérico. As binárias (0/1) e `Sex` (duas categorias) não precisam de transformação. As ordinais (`GenHlth`, `Age`, `Education`, `Income`, `Diabetes_012`) têm relação praticamente monótona com o alvo (por exemplo, % com histórico: 0,5% na faixa etária 1 até 24,0% na 13; 2,2% em `GenHlth` 1 até 34,0% em 5; 7,2%, 14,3% e 22,3% para `Diabetes_012` 0, 1 e 2), então o código ordinal preserva a informação. Testamos *one-hot* e não houve ganho (seção 3.3). |
| Transformação de atributos | **Sim: `PhysHlth`** | `log(1 + x)` para reduzir a assimetria (2,21 → 1,25). A redução é parcial por causa do excesso de zeros. Ganho pequeno, mas sem custo (seção 3.3). |
| Normalização e padronização | **Sim, só na Regressão Logística** | `StandardScaler` ajustado no treino: coloca IMC, `Age`, `GenHlth`, `Income` e `PhysHlth` na mesma escala, o que mantém os coeficientes comparáveis. A Árvore de Decisão **não** é escalonada, porque é invariante a mudanças de escala (confirmado: resultado idêntico com e sem escalonamento). |
| Seleção de atributos: remoção | **Sim** | Removemos `Education` e `Atividade física` (`PhysActivity`). Critérios: informação mútua ≤ 0,005, importância zero na árvore da Sprint 2, coeficiente praticamente nulo na regressão (−0,001 e 0,008) e, no caso de `Education`, correlação de 0,45 com `Income`. A remoção não alterou nenhuma métrica (F1 da regressão: 37,12% → 37,09%). Os dois atributos continuam na análise exploratória, onde apresentaram diferenças claras entre grupos. |
| Seleção de atributos: inclusão | **Sim** | Incluímos `DiffWalk` (dificuldade para caminhar), `PhysHlth` (dias de saúde física ruim) e `Diabetes_012`, que têm informação mútua de 0,018, 0,015 e 0,013, acima da de `Smoker`, `Sex` e `BMI`. O diabetes entra como um fator de risco entre outros; o foco do trabalho continua sendo a doença cardíaca. |
| Atributos não incluídos | **Mantidos de fora** | `MentHlth`, `CholCheck`, `Fruits`, `Veggies`, `HvyAlcoholConsump`, `AnyHealthcare` e `NoDocbcCost` (informação mútua ≤ 0,0024). Adicionar `MentHlth` teria ganho de apenas 0,05 ponto de F1; usar todos os 21 atributos, 0,10 ponto, ao custo de 9 atributos a mais. |
| `BMI` | **Mantido, com ressalva** | Tem a menor informação mútua entre os atributos mantidos (0,0027) e importância zero na árvore; removê-lo não muda os resultados (F1 37,84% sem IMC contra 37,82% com IMC). Foi mantido por ser uma variável explicitamente prevista nos objetivos do projeto e por já estar tratado; é o primeiro candidato à remoção se a próxima etapa buscar um modelo mais enxuto. |

**Conjunto final de atributos (12):** `HighBP`, `HighChol`, `BMI` (winsorizado), `Smoker`, `Stroke`, `GenHlth`, `Age`, `Sex`, `Income`, `DiffWalk`, `PhysHlth` (log) e `Diabetes_012`.

![Seleção de atributos](../../resultados_sprint2_3/figuras/s3_03_selecao_atributos.png)

**Multicolinearidade.** As maiores correlações entre os atributos finais são `GenHlth`–`PhysHlth` (0,52), `DiffWalk`–`PhysHlth` (0,48) e `GenHlth`–`DiffWalk` (0,46). São moderadas e esperadas (todas medem a condição geral de saúde); o maior fator de inflação da variância (VIF) calculado sobre os 15 candidatos foi 1,8, bem abaixo dos valores que costumam preocupar (5 a 10). Por isso nenhum atributo foi removido por colinearidade.

![Correlação entre os atributos finais](../../resultados_sprint2_3/figuras/s3_04_correlacao_final.png)

**Escalonamento.** A figura mostra os cinco atributos não binários antes e depois da padronização:

![Escalonamento](../../resultados_sprint2_3/figuras/s3_06_escalonamento.png)

Trecho do pré-processamento final (resumido do script):

```python
preproc = ColumnTransformer([
    ("imc", Winsorizer(1, 99), ["BMI"]),                    # limites p1/p99 aprendidos no treino
    ("log", FunctionTransformer(np.log1p), ["PhysHlth"]),
    ("resto", "passthrough", ["HighBP", "HighChol", "Smoker", "Stroke", "GenHlth",
                              "Age", "Sex", "Income", "DiffWalk", "Diabetes_012"]),
])
regressao = Pipeline([("imp", SimpleImputer(strategy="median")), ("pre", preproc),
                      ("esc", StandardScaler()),
                      ("m", LogisticRegression(max_iter=1000, class_weight="balanced", random_state=42))])
arvore    = Pipeline([("imp", SimpleImputer(strategy="median")), ("pre", preproc),
                      ("m", DecisionTreeClassifier(max_depth=5, min_samples_leaf=200,
                                                   class_weight="balanced", random_state=42))])
```

### 3. Resultados obtidos após o pré-processamento

Para medir o efeito de cada etapa, repetimos o treinamento da Sprint 2 (mesmos hiperparâmetros e mesmo split), acrescentando uma técnica por vez. O teste usa os mesmos 50.736 registros em todas as linhas da tabela.

#### 3.1. Efeito acumulado das etapas (conjunto de teste)

| Experimento | Modelo | Acurácia | Precisão | Recall | F1 | ROC AUC |
|---|---|---:|---:|---:|---:|---:|
| **E0** Sprint 2 (11 atributos, sem tratamento) | Árvore | 71,94% | 22,23% | 79,22% | 34,72% | 82,23% |
| | Regressão Logística | 74,81% | 24,26% | 78,89% | 37,10% | 84,35% |
| **E1** + winsorização do IMC | Árvore | 71,94% | 22,23% | 79,22% | 34,72% | 82,23% |
| | Regressão Logística | 74,82% | 24,27% | 78,93% | 37,12% | 84,35% |
| **E2** + remoção de `Education` e `PhysActivity` | Árvore | 71,94% | 22,23% | 79,22% | 34,72% | 82,23% |
| | Regressão Logística | 74,81% | 24,25% | 78,82% | 37,09% | 84,35% |
| **E3 (final)** + `DiffWalk`, `PhysHlth` (log), `Diabetes_012` | Árvore | 73,89% | 23,12% | 76,21% | 35,47% | 82,14% |
| | Regressão Logística | **75,41%** | **24,82%** | **79,37%** | **37,82%** | **84,62%** |

![Comparação antes e depois](../../resultados_sprint2_3/figuras/s3_05_comparacao_antes_depois.png)

Matrizes de confusão do conjunto final (linhas = real; colunas = previsto):

| Regressão Logística (E3) | Não (0) | Sim (1) | | Árvore de Decisão (E3) | Não (0) | Sim (1) |
|---|---:|---:|---|---|---:|---:|
| Não (0) | 34.469 | 11.488 | | Não (0) | 33.845 | 12.112 |
| Sim (1) | 986 | 3.793 | | Sim (1) | 1.137 | 3.642 |

Na Regressão Logística, em relação à Sprint 2, os falsos positivos caíram de 11.773 para 11.488 e os positivos encontrados subiram de 3.770 para 3.793.

#### 3.2. Os ganhos são reais? Validação cruzada

Como as diferenças são pequenas, comparamos E0 e E3 com validação cruzada estratificada de 5 partições (o pré-processamento é refeito dentro de cada partição). Valores: média ± desvio padrão.

| Experimento | Modelo | F1 | ROC AUC | Recall | Precisão |
|---|---|---:|---:|---:|---:|
| E0 Sprint 2 | Árvore | 34,71% ± 0,46 | 82,08% ± 0,35 | 78,37% ± 1,98 | 22,30% ± 0,49 |
| E3 final | Árvore | 34,67% ± 0,40 | 82,07% ± 0,33 | 78,23% ± 1,96 | 22,28% ± 0,45 |
| E0 Sprint 2 | Regressão Logística | 37,08% ± 0,38 | 84,42% ± 0,30 | 79,09% ± 0,46 | 24,22% ± 0,29 |
| E3 final | Regressão Logística | 37,58% ± 0,40 | 84,67% ± 0,29 | 79,26% ± 0,64 | 24,63% ± 0,29 |

**Leitura honesta dos resultados:**

- **Regressão Logística:** melhora pequena, mas consistente nos dois tipos de avaliação: cerca de **+0,5 a +0,7 ponto de F1** e **+0,25 a +0,3 ponto de ROC AUC**. É um ganho modesto, do tamanho do desvio padrão entre as partições (0,4 ponto), e não deve ser apresentado como grande avanço.
- **Árvore de Decisão:** o ganho de F1 observado no teste único (34,72% → 35,47%) **não se confirma** na validação cruzada (34,71% → 34,67%) nem no teste sem duplicatas (seção 3.4, onde o F1 cai). A mudança no teste único foi variação de amostra. Para a árvore, o pré-processamento não trouxe melhora mensurável, o que é esperado: ela já ignorava os atributos removidos e é insensível à escala.
- A conclusão da Sprint 2 se mantém: a Regressão Logística segue à frente da árvore em F1 e ROC AUC.
- O principal valor desta etapa é a **qualidade e a documentação**: base verificada, decisões justificadas, atributos redundantes removidos (12 em vez de 21 candidatos) e um pipeline sem vazamento de dados. A melhora de desempenho é secundária.

Importância e coeficientes do modelo final:

| Árvore (importância) | | Regressão Logística (coeficiente padronizado) | |
|---|---:|---|---:|
| Pressão alta | 0,398 | Faixa etária | 0,827 |
| Faixa etária | 0,239 | Saúde geral | 0,522 |
| Saúde geral | 0,238 | Sexo | 0,403 |
| Sexo | 0,049 | Colesterol alto | 0,320 |
| Colesterol alto | 0,037 | Pressão alta | 0,277 |
| AVC | 0,027 | AVC | 0,223 |
| Dificuldade p/ caminhar | 0,012 | Tabagismo | 0,185 |
| Demais (5 atributos) | < 0,001 | Renda | −0,125 |
| | | Dificuldade p/ caminhar | 0,115 |
| | | Diabetes | 0,110 |
| | | Dias de saúde física ruim | 0,072 |
| | | IMC | 0,015 |

Os fatores principais continuam sendo os mesmos da Sprint 2 (pressão alta, faixa etária e saúde geral). O coeficiente de `GenHlth` caiu de 0,633 para 0,522 porque `DiffWalk` e `PhysHlth`, correlacionados com ele, passaram a explicar parte do mesmo efeito. Como antes, isso mostra associação no modelo, não causalidade.

#### 3.3. Teste das decisões individuais (sobre a configuração final, teste único)

| Variação testada | Modelo | F1 | ROC AUC | Conclusão |
|---|---|---:|---:|---|
| **Configuração final** | Árvore / Regressão | 35,47% / 37,82% | 82,14% / 84,62% | — |
| `PhysHlth` sem `log(1+x)` | Regressão | 37,72% | 84,61% | O log ajuda um pouco (+0,10 ponto) |
| IMC sem winsorização | Regressão | 37,80% | 84,62% | Efeito praticamente nulo (+0,02 ponto), como esperado para 1,4% dos registros; mantida por robustez |
| IMC em faixas da OMS (*one-hot*) | Regressão | 37,82% | 84,61% | Sem ganho: o IMC é fraco de qualquer forma |
| `Age` e `GenHlth` em *one-hot* | Árvore / Regressão | 33,60% / 37,82% | 79,15% / 84,62% | Regressão igual; árvore **piora** (a árvore rasa se fragmenta). Mantido o código ordinal |
| `Diabetes_012` em *one-hot* | Regressão | 37,80% | 84,62% | Sem ganho. Mantido ordinal |
| Sem `BMI` | Regressão | 37,84% | 84,63% | Sem perda; ver ressalva sobre o IMC |
| Com `MentHlth` (log) | Regressão | 37,87% | 84,62% | +0,05 ponto, não compensa |
| Todos os 21 atributos | Regressão | 37,92% | 84,71% | +0,10 ponto de F1 com 9 atributos a mais; não compensa |

**Escalonamento (Regressão Logística, conjunto final):**

| Escalonamento | Acurácia | Precisão | Recall | F1 | ROC AUC |
|---|---:|---:|---:|---:|---:|
| Nenhum | 75,41% | 24,82% | 79,39% | 37,82% | 84,62% |
| MinMaxScaler | 75,39% | 24,81% | 79,39% | 37,80% | 84,62% |
| RobustScaler | 75,39% | 24,81% | 79,39% | 37,80% | 84,62% |
| **StandardScaler (adotado)** | 75,41% | 24,82% | 79,37% | 37,82% | 84,62% |

Com os atributos nesta faixa de valores, o escalonamento **não altera o desempenho**: a escolha do `StandardScaler` se justifica pela interpretabilidade dos coeficientes e por ser o padrão para modelos lineares, e não por melhorar métricas. Para a árvore, o resultado com e sem escalonamento é idêntico (F1 35,47%).

#### 3.4. Sensibilidade às duplicatas

Repetimos E0 e E3 removendo as duplicatas **antes** de dividir (a base cai para 229.781 registros e o teste tem 45.957).

| Experimento (sem duplicatas) | Modelo | F1 | ROC AUC | Recall |
|---|---|---:|---:|---:|
| E0 Sprint 2 | Árvore | 36,76% | 81,13% | 74,99% |
| E0 Sprint 2 | Regressão Logística | 37,64% | 83,20% | 77,48% |
| E3 final | Árvore | 35,90% | 81,14% | 76,98% |
| E3 final | Regressão Logística | 38,11% | 83,46% | 77,82% |

Sem duplicatas, o ROC AUC da regressão cai de 84,6% para 83,5%; mas essa queda não pode ser lida só como "efeito de vazamento", pois o teste também fica sem muitos negativos fáceis (perfis saudáveis repetidos). O que o experimento mostra é que a vantagem da Regressão Logística e o ganho do conjunto final para ela (+0,5 ponto de F1) se mantêm. Mantivemos as duplicatas na base, mas registramos como limitação que perfis idênticos podem aparecer ao mesmo tempo no treino e no teste.

### 4. Limitações e próximos passos

- Os ganhos de desempenho do pré-processamento são pequenos (Regressão Logística: +0,5 a +0,7 ponto de F1). Os critérios de seleção foram definidos com estatísticas do **treino** (informação mútua, correlação e importâncias da Sprint 2); a tabela de ablação usa o conjunto de teste e, por isso, a validação cruzada foi incluída para confirmar o que é estável.
- A natureza autorrelatada da base e o desbalanceamento (9,42%) permanecem. Não aplicamos reamostragem (como *oversampling*), mantendo `class_weight='balanced'`; isso pode ser avaliado nas próximas etapas, juntamente com o ajuste do limiar de decisão e de hiperparâmetros.
- A winsorização do IMC é uma escolha defensável, mas não verificável (não há como confirmar se os IMC > 70 são erros); o efeito é pequeno nesta base e o IMC é o primeiro candidato a sair do conjunto final.

---

## 8. Conclusão

Neste trabalho, o grupo analisou o conjunto BRFSS 2015 e investigou associações entre indicadores de saúde e histórico relatado de doença cardíaca coronariana ou infarto. Foram realizadas estatisticas descritivas, comparacoes entre grupos e treinados dois modelos simples: Árvore de Decisao e Regressão Logística.

Os resultados mostraram diferencas nas frequências de histórico cardiovascular conforme as características analisadas. Na comparação dos algoritmos, **Regressão Logística obteve o maior F1 entre os dois modelos**, de acordo com o F1 calculado. Entretanto, nenhuma tecnica deve ser julgada apenas pela acurácia ou utilizada como instrumento de diagnóstico.

As principais limitações são o uso de informações autorrelatadas, o desbalanceamento da variável principal, a ausência de investigação de causalidade e a avaliação em uma única divisao treino/teste. Como continuidade, seria interessante avaliar mais tecnicas, testar diferentes parâmetros e verificar resultados em dados de outros anos, apos confirmar a compatibilidade das variáveis.

### Considerações dos integrantes

**Flavio Caetano Costa:** Achei interessante que a Regressão Logística se saiu um pouco melhor no F1 (37,10%). As variáveis que mais apareceram nos dois modelos foram pressão alta, idade e saúde geral, o que bate com o que a gente já tinha visto na análise exploratória.

**João Vitor Avelar Marçal:** Os resultados mostraram que a Regressão Logística ficou com o melhor F1 (37,10%), enquanto a Árvore de Decisão pegou mais casos positivos (recall de 79,22%). Pressão alta, idade e saúde geral foram as que mais pesaram nos dois modelos.

**Lucas Albuquerque Ramos Moreira e Matos:** No final a Regressão Logística acabou com o F1 mais alto (37,10% contra 34,72% da Árvore). As variáveis que mais importaram foram praticamente as mesmas nos dois: pressão alta, faixa etária e saúde geral.

**Gabriel de Castro Sodré:** A Regressão Logística teve o melhor F1 (37,10%). Tanto ela quanto a Árvore destacaram pressão alta, idade e saúde geral como os fatores mais importantes, o que combina com as diferenças que a gente viu antes na exploração dos dados.

## Referências

- TÉBOUL, Alex. *Diabetes Health Indicators Dataset*. Kaggle. Disponivel em: https://www.kaggle.com/datasets/alexteboul/diabetes-health-indicators-dataset. Acesso em: 19 out. 2026.
- SCIKIT-LEARN DEVELOPERS. *DecisionTreeClassifier; LogisticRegression; train_test_split*. Disponivel em: https://scikit-learn.org/stable/. Acesso em: 19 out. 2026.
