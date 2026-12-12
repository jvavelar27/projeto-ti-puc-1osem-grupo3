"""Gera as tabelas pré-processadas da Sprint 3 (usadas na Sprint 4).

Uso (a partir da raiz do repositório):
    python scripts/01_preparar_dados.py

Entrada : dados/diabetes_012_health_indicators_BRFSS2015.csv
Saída   : dados/preprocessados/treino_preprocessado.csv
          dados/preprocessados/teste_preprocessado.csv
          dados/preprocessados/parametros_preprocessamento.json

Etapas (iguais às do notebook da Sprint 4):
  1. seleciona os 12 atributos finais e o alvo HeartDiseaseorAttack;
  2. divide em 80% treino / 20% teste (estratificado, random_state=42);
  3. winsoriza o IMC (BMI) nos percentis 1 e 99 *do treino*;
  4. aplica log(1 + x) em PhysHlth.
A padronização (StandardScaler) NÃO é aplicada aqui: ela é usada só na Regressão
Logística e fica dentro do Pipeline do scikit-learn (scripts/02_analise_final.py).
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

RAIZ = Path(__file__).resolve().parents[1]
CSV = RAIZ / "dados" / "diabetes_012_health_indicators_BRFSS2015.csv"
SAIDA = RAIZ / "dados" / "preprocessados"

FEATURES = ["HighBP", "HighChol", "BMI", "Smoker", "Stroke", "GenHlth", "Age", "Sex",
            "Income", "DiffWalk", "PhysHlth", "Diabetes_012"]
TARGET = "HeartDiseaseorAttack"


def main():
    df = pd.read_csv(CSV)
    X, y = df[FEATURES], df[TARGET]
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.20, random_state=42, stratify=y)

    lo, hi = np.percentile(X_tr["BMI"], [1, 99])  # limites aprendidos só no treino

    def transformar(X):
        X = X.copy()
        X["BMI"] = np.clip(X["BMI"], lo, hi)
        X["PhysHlth"] = np.log1p(X["PhysHlth"])
        return X.rename(columns={"PhysHlth": "PhysHlth_log1p"})

    SAIDA.mkdir(parents=True, exist_ok=True)
    tr = transformar(X_tr).assign(**{TARGET: y_tr})
    te = transformar(X_te).assign(**{TARGET: y_te})
    tr.to_csv(SAIDA / "treino_preprocessado.csv", index=False)
    te.to_csv(SAIDA / "teste_preprocessado.csv", index=False)
    json.dump({"BMI_p1": float(lo), "BMI_p99": float(hi), "n_treino": len(tr), "n_teste": len(te),
               "prevalencia_treino": float(y_tr.mean()), "prevalencia_teste": float(y_te.mean())},
              open(SAIDA / "parametros_preprocessamento.json", "w"), indent=2)
    print(f"treino: {tr.shape} | teste: {te.shape} | limites do IMC: [{lo:.0f}, {hi:.0f}]")


if __name__ == "__main__":
    main()
