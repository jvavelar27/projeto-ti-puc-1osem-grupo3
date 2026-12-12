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

![Grafico de frequencia da variavel principal](figuras/01_distribuicao_alvo.png)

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

![Histograma IMC](figuras/02_histograma_imc.png)

**Interpretacao:** o histograma apresenta a concentracao de valores de IMC e permite observar os extremos presentes na base, sem afirmar que o IMC causa qualquer doença.

### Faixa etária e histórico cardiovascular

![Percentual por categoria de idade](figuras/03_idade_porcentagem.png)

**Interpretacao:** as categorias de idade não são idades exatas, mas faixas ordenadas. Na base examinada, a menor proporção apareceu na categoria **1** e a maior na categoria **13**. Isso indica uma diferenca nas frequências relatadas entre faixas etárias, sem estabelecer causalidade.

### Comparação de indicadores de saúde

![Comparacao por indicador](figuras/04_comparacao_fatores.png)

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

![Matriz de confusao da Arvore](figuras/05_matriz_arvore.png)

A árvore obteve **71,94% de acurácia**, **22,23% de precisão**, **79,22% de recall** e **34,72% de F1**. Sua matriz de confusao mostra os acertos e erros em cada classe, inclusive os positivos não identificados.

#### Interpretacao do Modelo 1

As cinco variáveis de maior importância no funcionamento da árvore foram: **Pressao alta** (0,399), **Faixa etária** (0,239), **Saúde geral** (0,238), **Sexo** (0,049), **Colesterol alto** (0,040). Essa medida representa quanto cada atributo participou das decisões do modelo. Importancia no algoritmo não e prova de relação de causa e efeito.

![Importancia das variaveis da arvore](figuras/07_importancia_arvore.png)

### Resultados do Modelo 2 - Regressão Logística

Matriz de confusao:

| Situacao real / Prevista | Não (0) | Sim (1) |
|---|---:|---:|
| Não (0) | 34184 | 11773 |
| Sim (1) | 1009 | 3770 |

![Matriz de confusao da Regressao](figuras/06_matriz_regressao_logistica.png)

A regressao logística obteve **74,81% de acurácia**, **24,26% de precisão**, **78,89% de recall** e **37,10% de F1**.

#### Interpretacao do Modelo 2

Os maiores coeficientes em valor absoluto, apos a padronização, foram: **Faixa etária** (0,850), **Saúde geral** (0,633), **Sexo** (0,392), **Colesterol alto** (0,330), **Pressao alta** (0,293). Coeficientes positivos aumentam a probabilidade prevista pelo modelo; coeficientes negativos reduzem essa estimativa, mantendo as outras variáveis constantes no modelo. Isso **não permite afirmar causalidade**.

![Coeficientes da Regressao Logistica](figuras/08_coeficientes_logistica.png)

### Análise comparativa dos modelos

O resultado dos testes mostrou que **Regressão Logística obteve o maior F1 entre os dois modelos**, considerando esse indicador isoladamente. A **Árvore de Decisao** e mais fácil de acompanhar como um conjunto de perguntas, enquanto a **Regressão Logística** combina numericamente todas as variáveis para produzir a estimativa.

Na escolha de um modelo para este conjunto de dados, o **recall** merece atencao, pois indica quantos casos positivos foram identificados. Por outro lado, um recall mais alto pode aumentar os falsos positivos, o que reduz a precisão. As métricas devem ser analisadas em conjunto.

A avaliação foi feita em **um único conjunto de teste**; não foi utilizada validação cruzada nem ajuste avancado de parâmetros, o que limita a generalização da comparação. A caracteristica desbalanceada dos dados e outra limitacao relevante.

### Distribuição do modelo (opcional)

Não foi criado um aplicativo ou pacote de distribuição dos modelos, pois esta etapa e opcional no roteiro e o foco do trabalho e academico. Os codigos-fonte permitem repetir os experimentos.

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
