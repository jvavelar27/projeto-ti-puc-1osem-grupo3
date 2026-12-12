"""Sprint 5 - análise final dos modelos.

Uso (a partir da raiz do repositório):
    python scripts/02_analise_final.py

Reajusta os três modelos da Sprint 4 com os hiperparâmetros e limiares finais
(resultados_sprint4/configuracao_final.json), sem refazer a busca, e produz:
  - conferência das métricas contra resultados_sprint4/tabela_comparativa_teste.csv;
  - matrizes de confusão em números;
  - intervalos de confiança (bootstrap pareado) para a diferença entre modelos;
  - desempenho por subgrupo (faixa etária, sexo, saúde geral, pressão alta, AVC, diabetes);
  - perfil dos acertos e erros do melhor modelo;
  - curva de ganho (quantos positivos são encontrados ao revisar os x% de maior risco).
Saída: resultados_sprint5/ (tabelas .csv e figuras .png).
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, average_precision_score, confusion_matrix, f1_score,
                             precision_score, recall_score, roc_auc_score)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer, StandardScaler
from sklearn.tree import DecisionTreeClassifier

RAIZ = Path(__file__).resolve().parents[1]
CSV = RAIZ / "dados" / "diabetes_012_health_indicators_BRFSS2015.csv"
CONFIG = RAIZ / "resultados_sprint4" / "configuracao_final.json"
TABELA_S4 = RAIZ / "resultados_sprint4" / "tabela_comparativa_teste.csv"
OUT = RAIZ / "resultados_sprint5"
OUT.mkdir(exist_ok=True)

FEATURES = ["HighBP", "HighChol", "BMI", "Smoker", "Stroke", "GenHlth", "Age", "Sex",
            "Income", "DiffWalk", "PhysHlth", "Diabetes_012"]
TARGET = "HeartDiseaseorAttack"
NOMES = {"Arvore": "Árvore de Decisão", "RegLog": "Regressão Logística", "HistGB": "Gradient Boosting"}
CORES = {"Arvore": "#257de0", "RegLog": "#f47230", "HistGB": "#00b894"}
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"figure.facecolor": "white", "axes.facecolor": "white", "savefig.facecolor": "white",
                     "axes.edgecolor": GRID, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": GRID, "axes.axisbelow": True, "legend.frameon": False,
                     "axes.titleweight": "bold", "font.size": 10})


# ----------------------------------------------------------------------------- pipelines (iguais à Sprint 4)
class Winsorizer(BaseEstimator, TransformerMixin):
    def __init__(self, low=1, high=99):
        self.low, self.high = low, high

    def fit(self, X, y=None):
        self.lo_, self.hi_ = np.percentile(X, [self.low, self.high], axis=0)
        return self

    def transform(self, X):
        return np.clip(X, self.lo_, self.hi_)


def make_pre():
    return ColumnTransformer([
        ("imc", Winsorizer(1, 99), ["BMI"]),
        ("log", FunctionTransformer(np.log1p), ["PhysHlth"]),
        ("resto", "passthrough", ["HighBP", "HighChol", "Smoker", "Stroke", "GenHlth", "Age", "Sex",
                                  "Income", "DiffWalk", "Diabetes_012"]),
    ])


def imp():
    return SimpleImputer(strategy="median").set_output(transform="pandas")


def make_modelo(nome, params):
    if nome == "Arvore":
        p = dict(class_weight="balanced", random_state=42); p.update(params)
        return Pipeline([("imp", imp()), ("pre", make_pre()), ("m", DecisionTreeClassifier(**p))])
    if nome == "RegLog":
        p = dict(max_iter=1000, random_state=42); p.update(params)
        return Pipeline([("imp", imp()), ("pre", make_pre()), ("esc", StandardScaler()), ("m", LogisticRegression(**p))])
    p = dict(class_weight="balanced", random_state=42); p.update(params)
    return Pipeline([("imp", imp()), ("pre", make_pre()), ("m", HistGradientBoostingClassifier(**p))])


def met(y, proba, t):
    pred = (proba >= t).astype(int)
    return dict(acuracia=accuracy_score(y, pred), precisao=precision_score(y, pred), recall=recall_score(y, pred),
                f1=f1_score(y, pred), roc_auc=roc_auc_score(y, proba), pr_auc=average_precision_score(y, proba))


def faixa_idade(a):
    return pd.cut(a, [0, 4, 8, 10, 13], labels=["18–39", "40–59", "60–69", "70 ou mais"])


def main():
    df = pd.read_csv(CSV)
    X, y = df[FEATURES], df[TARGET]
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.20, random_state=42, stratify=y)
    cfg = json.load(open(CONFIG))

    # ---- 1. reajuste dos modelos finais e conferência com a Sprint 4
    proba, lim = {}, {}
    for n in NOMES:
        m = make_modelo(n, cfg[n]["params"]).fit(X_tr, y_tr)
        proba[n], lim[n] = m.predict_proba(X_te)[:, 1], cfg[n]["limiar"]
        print("ajustado:", n, flush=True)

    linhas = []
    for n in NOMES:
        r = {k: round(100 * v, 2) for k, v in met(y_te, proba[n], lim[n]).items()}
        linhas.append(dict(modelo=NOMES[n], limiar=round(lim[n], 2), **r))
    final = pd.DataFrame(linhas)
    ref = pd.read_csv(TABELA_S4)
    ref = ref[ref.configuracao == "Ajustado + limiar"].set_index("modelo")
    final["f1_sprint4"] = final["modelo"].map(ref["f1"])
    final["dif_f1"] = (final["f1"] - final["f1_sprint4"]).round(2)
    final.to_csv(OUT / "conferencia_metricas_finais.csv", index=False)
    print(final.to_string(index=False))

    # ---- 2. matrizes de confusão
    cm_rows = []
    for n in NOMES:
        tn, fp, fn, tp = confusion_matrix(y_te, (proba[n] >= lim[n]).astype(int)).ravel()
        cm_rows.append(dict(modelo=NOMES[n], limiar=round(lim[n], 2), verdadeiros_negativos=tn, falsos_positivos=fp,
                            falsos_negativos=fn, verdadeiros_positivos=tp))
    pd.DataFrame(cm_rows).to_csv(OUT / "matrizes_confusao.csv", index=False)

    # ---- 3. bootstrap pareado (diferença entre modelos no mesmo conjunto de teste)
    rng = np.random.default_rng(42)
    yv = y_te.to_numpy()
    idx = [rng.integers(0, len(yv), len(yv)) for _ in range(1000)]
    def f1_t(n, i): return f1_score(yv[i], (proba[n][i] >= lim[n]).astype(int))
    def ap(n, i): return average_precision_score(yv[i], proba[n][i])
    boot = {n: dict(f1=np.array([f1_t(n, i) for i in idx]), pr=np.array([ap(n, i) for i in idx])) for n in NOMES}
    comp = []
    for a, b in [("HistGB", "RegLog"), ("HistGB", "Arvore"), ("RegLog", "Arvore")]:
        for met_nome, rot in [("f1", "F1 (limiar final)"), ("pr", "PR-AUC")]:
            d = 100 * (boot[a][met_nome] - boot[b][met_nome])
            comp.append(dict(comparacao=f"{NOMES[a]} − {NOMES[b]}", metrica=rot, diferenca_media=round(d.mean(), 2),
                             ic95_inf=round(np.percentile(d, 2.5), 2), ic95_sup=round(np.percentile(d, 97.5), 2),
                             zero_dentro_do_ic=bool(np.percentile(d, 2.5) <= 0 <= np.percentile(d, 97.5))))
    pd.DataFrame(comp).to_csv(OUT / "bootstrap_diferencas.csv", index=False)
    print(pd.DataFrame(comp).to_string(index=False))

    # ---- 4. desempenho por subgrupo
    Xt = X_te.copy()
    Xt["y"] = yv
    grupos = {
        "Faixa etária": faixa_idade(Xt["Age"]),
        "Sexo": Xt["Sex"].map({0: "Feminino", 1: "Masculino"}),
        "Saúde geral": pd.cut(Xt["GenHlth"], [0, 2, 3, 5], labels=["Excelente/muito boa (1–2)", "Boa (3)", "Regular/ruim (4–5)"]),
        "Pressão alta": Xt["HighBP"].map({0: "Não", 1: "Sim"}),
        "AVC": Xt["Stroke"].map({0: "Não", 1: "Sim"}),
        "Diabetes": Xt["Diabetes_012"].map({0: "Não", 1: "Pré-diabetes", 2: "Diabetes"}),
    }
    sub = []
    for gnome, serie in grupos.items():
        for cat in serie.cat.categories if hasattr(serie, "cat") else sorted(serie.unique()):
            mask = (serie == cat).to_numpy()
            yy = yv[mask]
            for n in NOMES:
                pred = (proba[n][mask] >= lim[n]).astype(int)
                sub.append(dict(grupo=gnome, categoria=str(cat), modelo=NOMES[n], n=int(mask.sum()),
                                prevalencia=round(100 * yy.mean(), 2), pct_previsto_positivo=round(100 * pred.mean(), 2),
                                recall=round(100 * recall_score(yy, pred, zero_division=0), 2),
                                precisao=round(100 * precision_score(yy, pred, zero_division=0), 2),
                                f1=round(100 * f1_score(yy, pred, zero_division=0), 2),
                                positivos_perdidos=int(((pred == 0) & (yy == 1)).sum())))
    sub = pd.DataFrame(sub)
    sub.to_csv(OUT / "desempenho_por_subgrupo.csv", index=False)

    # ---- 5. perfil dos acertos e erros (melhor modelo: Gradient Boosting)
    melhor = "HistGB"
    pred = (proba[melhor] >= lim[melhor]).astype(int)
    Xt["tipo"] = np.select([(pred == 1) & (yv == 1), (pred == 0) & (yv == 1), (pred == 1) & (yv == 0)], ["VP", "FN", "FP"], "VN")
    perfil = Xt.groupby("tipo")[["Age", "GenHlth", "HighBP", "HighChol", "Stroke", "DiffWalk", "Smoker", "Sex", "BMI", "PhysHlth", "Income"]].mean().round(2)
    perfil.insert(0, "n", Xt["tipo"].value_counts())
    perfil.to_csv(OUT / "perfil_acertos_erros_gradient_boosting.csv")
    print(perfil.to_string())

    # ---- 6. curva de ganho
    ganho = []
    for n in NOMES:
        ordem = np.argsort(-proba[n])
        acum = np.cumsum(yv[ordem]) / yv.sum()
        for frac in (0.05, 0.10, 0.20, 0.30, 0.50):
            k = int(frac * len(yv))
            ganho.append(dict(modelo=NOMES[n], pct_populacao_revisada=int(100 * frac), pct_positivos_encontrados=round(100 * acum[k - 1], 1),
                              precisao_no_topo=round(100 * yv[ordem][:k].mean(), 1), lift=round(yv[ordem][:k].mean() / yv.mean(), 2)))
    pd.DataFrame(ganho).to_csv(OUT / "curva_de_ganho.csv", index=False)
    print(pd.DataFrame(ganho).to_string(index=False))

    # ---- figuras
    fig, ax = plt.subplots(figsize=(6.5, 4.4))
    for n in NOMES:
        ordem = np.argsort(-proba[n]); acum = np.concatenate([[0], np.cumsum(yv[ordem]) / yv.sum()])
        ax.plot(np.linspace(0, 100, len(acum)), 100 * acum, color=CORES[n], lw=2, label=NOMES[n])
    ax.plot([0, 100], [0, 100], color=INK2, ls="--", lw=1, label="Seleção aleatória")
    ax.set_xlabel("% da população revisada (do maior para o menor risco)"); ax.set_ylabel("% dos casos positivos encontrados")
    ax.set_title("Curva de ganho (conjunto de teste)"); ax.legend(loc="lower right", fontsize=9)
    plt.tight_layout(); plt.savefig(OUT / "fig6_curva_de_ganho.png", dpi=160); plt.close()

    s = sub[(sub.grupo == "Faixa etária") & (sub.modelo == NOMES[melhor])]
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.2))
    x = np.arange(len(s)); w = 0.38
    axs[0].bar(x - w / 2, s["recall"], w, color=CORES[melhor], label="Recall"); axs[0].bar(x + w / 2, s["precisao"], w, color=CORES[melhor], alpha=0.4, label="Precisão")
    for i, (r, p) in enumerate(zip(s["recall"], s["precisao"])):
        axs[0].text(i - w / 2, r + 1, f"{r:.0f}", ha="center", fontsize=8); axs[0].text(i + w / 2, p + 1, f"{p:.0f}", ha="center", fontsize=8)
    axs[0].set_xticks(x); axs[0].set_xticklabels(s["categoria"]); axs[0].set_xlabel("Faixa etária (anos)"); axs[0].set_ylabel("% (teste)")
    axs[0].set_title("Gradient Boosting: recall e precisão por faixa etária"); axs[0].legend(fontsize=9); axs[0].grid(axis="x", visible=False)
    axs[1].bar(x, s["prevalencia"], color=INK2, alpha=0.7)
    for i, v in enumerate(s["prevalencia"]): axs[1].text(i, v + 0.4, f"{v:.1f}%", ha="center", fontsize=8)
    axs[1].set_xticks(x); axs[1].set_xticklabels(s["categoria"]); axs[1].set_xlabel("Faixa etária (anos)"); axs[1].set_ylabel("% com histórico cardíaco")
    axs[1].set_title("Prevalência do alvo por faixa etária"); axs[1].grid(axis="x", visible=False)
    plt.tight_layout(); plt.savefig(OUT / "fig7_desempenho_por_faixa_etaria.png", dpi=160); plt.close()
    print("ok -> resultados_sprint5/")


if __name__ == "__main__":
    main()
