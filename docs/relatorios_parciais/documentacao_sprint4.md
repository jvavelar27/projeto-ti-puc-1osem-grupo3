# Sprint 4 – Modelos treinados: documentação

## 0. Dados e reprodução
- **Base:** *Diabetes Health Indicators Dataset* (BRFSS 2015, CDC), disponível no Kaggle: https://www.kaggle.com/datasets/alexteboul/diabetes-health-indicators-dataset
- **Arquivo usado:** `diabetes_012_health_indicators_BRFSS2015.csv` (253.680 registros; 202.944 no treino e 50.736 no teste). Alvo: `HeartDiseaseorAttack`.
- **Os dados estão na pasta `dados/` do repositório:** `diabetes_012_health_indicators_BRFSS2015.csv` (253.680 registros, usado nos modelos), `diabetes_binary_health_indicators_BRFSS2015.csv` (253.680 registros) e `diabetes_binary_5050split_health_indicators_BRFSS2015.csv` (70.692 registros, balanceada). O notebook `Sprint_4_grupo3.ipynb` baixa a base do Kaggle com `kagglehub` (célula 1), e o `resultados_sprint2_3/preprocessamento_sprint3.py` recebe o caminho do CSV como argumento; é possível apontar ambos para `dados/`.
- **Para reproduzir:** abrir o notebook no Google Colab (botão no topo do notebook) e executar as células em ordem. O split (80/20 estratificado, `random_state=42`) é fixo, então os números devem bater com os desta documentação.
- **Código de treino e avaliação:** `Sprint_4_grupo3.ipynb` (ajuste de hiperparâmetros, escolha do limiar, métricas e figuras). Resultados em `resultados_sprint4/`; pré-processamento e resultados das sprints anteriores em `resultados_sprint2_3/`.

## 1. Objetivo e continuidade
Esta etapa treina e avalia modelos de classificação para prever o histórico relatado de doença cardíaca coronariana ou infarto (HeartDiseaseorAttack), a partir do pré-processamento da Sprint 3: 12 atributos finais, winsorização do IMC entre os percentis 1 e 99 do treino, log(1+x) em PhysHlth e padronização apenas para a Regressão Logística. O split é o mesmo das sprints anteriores (80/20 estratificado, random_state=42; 202.944 registros de treino e 50.736 de teste). Como verificação, a configuração da Sprint 3 foi reproduzida e os números batem exatamente (Árvore F1 35,47%; Regressão Logística F1 37,82%).

## 2. Algoritmos escolhidos e justificativas
- **Árvore de Decisão** – fácil de explicar como um conjunto de perguntas sobre os atributos, o que atende o público da base (estudantes e analistas de saúde pública que precisam interpretar o modelo). Não depende de escala e captura interações simples.
- **Regressão Logística** – referência clássica para classificação binária; os coeficientes padronizados mostram o sentido e o peso de cada fator, o que dá interpretabilidade. Ajuda a testar se a relação entre os atributos e o alvo é aproximadamente linear.
- **Gradient Boosting (HistGradientBoostingClassifier)** – modelo novo nesta sprint. Combina muitas árvores pequenas e captura interações e não linearidades que uma árvore rasa e um modelo linear não capturam. Lida bem com variáveis ordinais, é rápido em 250 mil linhas e mostra se há ganho de desempenho além dos modelos simples.

## 3. Ajuste de hiperparâmetros
A busca usou validação cruzada estratificada de 5 partições apenas no conjunto de treino; o teste não foi usado em nenhuma escolha. A métrica de seleção foi o PR-AUC (average precision), adequada ao desbalanceamento (9,42% de positivos) e independente do limiar de decisão. Árvore e Regressão Logística usaram busca em grade; o Gradient Boosting usou busca aleatória com 10 combinações.

| Modelo | Espaço de busca | Melhor configuração | PR-AUC (validação cruzada): padrão → ajustado |
|---|---|---|---|
| Árvore de Decisão | max_depth {4, 6, 8, 10}; min_samples_leaf {100, 200, 500}; criterion {gini, entropy} | gini, max_depth 10, min_samples_leaf 100 | 0,3106 → 0,3546 ± 0,0089 |
| Regressão Logística | C {0,01; 0,1; 1; 10}; class_weight {balanced, None} | C = 0,01; class_weight None | 0,3716 → 0,3717 ± 0,0089 |
| Gradient Boosting | learning_rate, max_leaf_nodes, min_samples_leaf, l2_regularization, max_iter | learning_rate 0,05; max_leaf_nodes 31; min_samples_leaf 20; l2 10; max_iter 200 | 0,3752 → 0,3756 ± 0,0100 |

A Árvore da Sprint 2 (profundidade 5) era a que mais perdia por falta de capacidade: aprofundá-la rendeu o maior ganho. Na Regressão Logística e no Gradient Boosting o ajuste quase não mudou o PR-AUC.

## 4. Limiar de decisão
Os modelos produzem probabilidades, e o limiar de 0,5 não é necessariamente o melhor ponto de corte com 9,4% de positivos. O limiar foi escolhido maximizando o F1 em previsões fora da partição (validação cruzada dentro do treino): **0,72** na Árvore, **0,19** na Regressão Logística e **0,72** no Gradient Boosting. Na Regressão Logística, ao remover o class_weight (melhor PR-AUC na busca), as probabilidades passam a refletir a prevalência real e o limiar 0,5 deixa de fazer sentido (recall de 12,3% no teste); por isso o limiar ótimo é baixo.

## 5. Resultados no conjunto de teste (50.736 registros, valores em %)
| Modelo | Configuração | Limiar | Acurácia | Precisão | Recall | F1 | ROC AUC | PR-AUC |
|---|---|---|---|---|---|---|---|---|
| Árvore de Decisão | Sprint 3 (padrão) | 0,50 | 73,89 | 23,12 | 76,21 | 35,47 | 82,14 | 30,91 |
| Árvore de Decisão | Ajustada | 0,50 | 73,13 | 23,27 | 80,64 | 36,12 | 83,79 | 34,73 |
| Árvore de Decisão | Ajustada + limiar | 0,72 | 85,47 | 33,14 | 53,34 | 40,88 | 83,79 | 34,73 |
| Regressão Logística | Sprint 3 (padrão) | 0,50 | 75,41 | 24,82 | 79,37 | 37,82 | 84,62 | 36,11 |
| Regressão Logística | Ajustada | 0,50 | 90,68 | 52,22 | 12,28 | 19,89 | 84,61 | 36,11 |
| Regressão Logística | Ajustada + limiar | 0,19 | 85,64 | 33,72 | 54,30 | 41,61 | 84,61 | 36,11 |
| Gradient Boosting | Sprint 3 (padrão) | 0,50 | 73,60 | 23,80 | 81,86 | 36,87 | 84,88 | 37,02 |
| Gradient Boosting | Ajustado | 0,50 | 73,57 | 23,83 | 82,21 | 36,95 | 84,93 | 37,14 |
| Gradient Boosting | Ajustado + limiar | 0,72 | 85,91 | 34,40 | 54,68 | 42,23 | 84,93 | 37,14 |

A linha Sprint 3 (padrão) de cada modelo usa os hiperparâmetros da Sprint 2/3 e limiar 0,5, para comparação direta. Matrizes de confusão, curvas ROC e Precisão-Recall, F1 por limiar e importância por permutação estão nas figuras `fig1` a `fig5` da pasta `resultados_sprint4`.

## 6. Comparação inicial dos modelos
- **Os três modelos separam bem os casos**: ROC AUC entre 0,84 e 0,85 e PR-AUC entre 0,35 e 0,37, bem acima da prevalência de 9,4%. Regressão Logística e Gradient Boosting ficaram praticamente empatados (a diferença de PR-AUC na validação cruzada, 0,0039, é menor que o desvio de cerca de 0,01); a Árvore ficou um pouco atrás.
- **O Gradient Boosting teve o maior F1 (42,23%) e o maior PR-AUC**, mas a vantagem sobre a Regressão Logística (41,61%) é pequena e não deve ser tratada como definitiva. A Regressão Logística tem a vantagem da interpretabilidade.
- **A maior mudança vem do limiar, e ela é uma troca**: com o limiar ajustado o F1 sobe de 35–38% para 41–42% e a precisão de cerca de 23–25% para 33–34%, mas o recall cai de 76–82% para 53–55%. Não há um limiar melhor em termos absolutos; depende de priorizar a identificação dos casos (limiar 0,5 com class_weight balanced) ou reduzir falsos alarmes (limiar ajustado). Os dois pontos de operação estão na tabela.
- **Fatores mais importantes no Gradient Boosting (permutação)**: saúde geral (GenHlth), faixa etária (Age), AVC (Stroke), sexo, colesterol alto e pressão alta, na mesma linha do que a análise exploratória e as Sprints 2 e 3 já indicavam. Isso mostra associação no modelo, não causalidade.

## 7. Limitações e próximos passos
- A comparação final usa uma única divisão treino/teste; a validação cruzada foi usada no ajuste, mas as diferenças entre Regressão Logística e Gradient Boosting são pequenas.
- A busca do Gradient Boosting testou só 10 combinações; uma busca maior ou outros modelos (por exemplo Random Forest) podem ser avaliados.
- O limiar foi escolhido pelo F1; se o objetivo priorizar o recall, o limiar pode ser fixado por um recall mínimo.
- Permanecem as limitações da base: dados autorrelatados, desbalanceamento e linhas duplicadas mantidas, que podem aparecer no treino e no teste ao mesmo tempo.
- Os modelos têm finalidade acadêmica e exploratória, sem uso diagnóstico.

## 8. Arquivos gerados (pasta resultados_sprint4)
tabela_comparativa_teste.csv, validacao_cruzada_ajuste.csv, importancia_permutacao_histgb.csv, configuracao_final.json, modelos_ajustados.joblib e as figuras fig1 a fig5 (curvas ROC/PR, métricas por modelo, matrizes de confusão, F1 por limiar e importância por permutação).
