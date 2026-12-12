"""Sprint 3 - Pre-processamento dos dados (BRFSS 2015, alvo HeartDiseaseorAttack).

Uso:  python preprocessamento_sprint3.py CAMINHO/diabetes_012_health_indicators_BRFSS2015.csv

Gera (na pasta do script): tabelas sprint3_*.csv e figuras em figuras/s3_*.png.
Todas as transformacoes sao ajustadas SOMENTE com o conjunto de treino
(Pipeline do scikit-learn), usando o mesmo split da Sprint 2
(80/20, estratificado, random_state=42).
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.compose import ColumnTransformer
from sklearn.feature_selection import mutual_info_classif
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, confusion_matrix, f1_score,
                             precision_score, recall_score, roc_auc_score)
from sklearn.model_selection import StratifiedKFold, cross_validate, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import (FunctionTransformer, MinMaxScaler, OneHotEncoder,
                                   RobustScaler, StandardScaler)
from sklearn.tree import DecisionTreeClassifier

SEED = 42
TARGET = "HeartDiseaseorAttack"
AQUI = Path(__file__).resolve().parent
FIG = AQUI / "figuras"
FIG.mkdir(exist_ok=True)

BASE11 = ["HighBP", "HighChol", "BMI", "Smoker", "Stroke", "PhysActivity",
          "GenHlth", "Age", "Sex", "Education", "Income"]
NOMES = {"HighBP": "Pressão alta", "HighChol": "Colesterol alto", "BMI": "IMC",
         "Smoker": "Tabagismo", "Stroke": "AVC", "PhysActivity": "Atividade física",
         "GenHlth": "Saúde geral", "Age": "Faixa etária", "Sex": "Sexo",
         "Education": "Escolaridade", "Income": "Renda", "DiffWalk": "Dificuldade p/ caminhar",
         "PhysHlth": "Dias de saúde física ruim", "MentHlth": "Dias de saúde mental ruim",
         "Diabetes_012": "Diabetes (0/1/2)", "CholCheck": "Exame de colesterol",
         "Fruits": "Consome frutas", "Veggies": "Consome vegetais",
         "HvyAlcoholConsump": "Consumo elevado de álcool", "AnyHealthcare": "Plano de saúde",
         "NoDocbcCost": "Sem médico por custo"}


# ----------------------------------------------------------------- transformadores
class Winsorizer(BaseEstimator, TransformerMixin):
    """Limita (clip) cada coluna aos percentis inferior/superior do TREINO."""

    def __init__(self, lower=1, upper=99):
        self.lower, self.upper = lower, upper

    def fit(self, X, y=None):
        X = np.asarray(X, dtype=float)
        self.lo_ = np.percentile(X, self.lower, axis=0)
        self.hi_ = np.percentile(X, self.upper, axis=0)
        return self

    def transform(self, X):
        return np.clip(np.asarray(X, dtype=float), self.lo_, self.hi_)

    def get_feature_names_out(self, input_features=None):
        return np.asarray(input_features, dtype=object)


def faixa_oms(X):
    """IMC -> faixa OMS (0 baixo peso, 1 normal, 2 sobrepeso, 3 obes. I, 4 obes. II+)."""
    b = np.asarray(X, dtype=float).ravel()
    return np.digitize(b, [18.5, 25, 30, 35]).reshape(-1, 1)


def montar(cfg, modelo):
    """cfg: features, winsor_bmi, log_cols, bmi_oms, onehot, scaler."""
    feats = list(cfg["features"])
    bloco, usados = [], set()
    if cfg.get("winsor_bmi") and "BMI" in feats:
        bloco.append(("bmi", Winsorizer(1, 99), ["BMI"])); usados.add("BMI")
    if cfg.get("bmi_oms") and "BMI" in feats:
        bloco.append(("bmi_oms", Pipeline([
            ("w", Winsorizer(1, 99)), ("f", FunctionTransformer(faixa_oms, validate=False)),
            ("o", OneHotEncoder(drop="first", sparse_output=False))]), ["BMI"]))
        usados.add("BMI")
    log_cols = [c for c in cfg.get("log_cols", []) if c in feats]
    if log_cols:
        bloco.append(("log", FunctionTransformer(np.log1p, feature_names_out="one-to-one"), log_cols))
        usados.update(log_cols)
    oh = [c for c in cfg.get("onehot", []) if c in feats]
    if oh:
        bloco.append(("oh", OneHotEncoder(drop="first", sparse_output=False), oh)); usados.update(oh)
    resto = [c for c in feats if c not in usados]
    bloco.append(("resto", "passthrough", resto))
    ct = ColumnTransformer(bloco, verbose_feature_names_out=False)
    passos = [("imp", SimpleImputer(strategy="median").set_output(transform="pandas")), ("ct", ct)]
    if modelo == "logistica":
        esc = {"standard": StandardScaler(), "minmax": MinMaxScaler(),
               "robust": RobustScaler(), "none": None}[cfg.get("scaler", "standard")]
        if esc is not None:
            passos.append(("scaler", esc))
        passos.append(("m", LogisticRegression(max_iter=1000, class_weight="balanced", random_state=SEED)))
    else:
        if cfg.get("scaler_arvore"):
            passos.append(("scaler", StandardScaler()))
        passos.append(("m", DecisionTreeClassifier(max_depth=5, min_samples_leaf=200,
                                                   class_weight="balanced", random_state=SEED)))
    return Pipeline(passos)


def metricas(pipe, Xtr, ytr, Xte, yte):
    pipe.fit(Xtr, ytr)
    p = pipe.predict(Xte)
    s = pipe.predict_proba(Xte)[:, 1]
    tn, fp, fn, tp = confusion_matrix(yte, p).ravel()
    return dict(Acuracia=accuracy_score(yte, p), Precisao=precision_score(yte, p),
                Recall=recall_score(yte, p), F1=f1_score(yte, p), ROC_AUC=roc_auc_score(yte, s),
                VN=tn, FP=fp, FN=fn, VP=tp)


def rodar(nome, cfg, dados, linhas):
    Xtr, ytr, Xte, yte = dados
    for modelo in ("arvore", "logistica"):
        r = metricas(montar(cfg, modelo), Xtr, ytr, Xte, yte)
        linhas.append({"Experimento": nome, "Modelo": "Árvore de Decisão" if modelo == "arvore"
                       else "Regressão Logística", "N_atributos": len(cfg["features"]), **r})


def split(df, feats):
    X, y = df[feats], df[TARGET]
    return train_test_split(X, y, test_size=0.20, random_state=SEED, stratify=y)


def main(caminho):
    df = pd.read_csv(caminho)
    y = df[TARGET].astype(int)
    todos = [c for c in df.columns if c != TARGET]
    tr_idx, te_idx = train_test_split(df.index, test_size=0.20, random_state=SEED, stratify=y)
    treino, teste = df.loc[tr_idx], df.loc[te_idx]

    # ------------------------------------------------ 1. diagnostico
    diag = {
        "registros": len(df), "colunas": df.shape[1], "celulas_ausentes": int(df.isna().sum().sum()),
        "valores_nao_inteiros": int(sum((df[c] % 1 != 0).sum() for c in df.columns)),
        "linhas_duplicadas": int(df.duplicated().sum()),
        "taxa_alvo_com_duplicadas_pct": 100 * y.mean(),
        "taxa_alvo_sem_duplicadas_pct": 100 * df[~df.duplicated()][TARGET].mean(),
        "taxa_alvo_nas_duplicadas_removidas_pct": 100 * df[df.duplicated()][TARGET].mean(),
    }
    pd.Series(diag).to_csv(AQUI / "sprint3_diagnostico.csv", header=["valor"])

    # ------------------------------------------------ 2. outliers
    b = treino.BMI
    q1, q3 = b.quantile([.25, .75]); iqr = q3 - q1
    lim_i, lim_s = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    p1, p99 = np.percentile(b, [1, 99])
    out = pd.DataFrame([
        ["Fora de [Q1-1,5·IQR; Q3+1,5·IQR] = [%.1f; %.1f]" % (lim_i, lim_s), int(((b < lim_i) | (b > lim_s)).sum()),
         100 * ((b < lim_i) | (b > lim_s)).mean(), 100 * treino.loc[(b < lim_i) | (b > lim_s), TARGET].mean()],
        ["Abaixo do percentil 1 (< %.0f)" % p1, int((b < p1).sum()), 100 * (b < p1).mean(),
         100 * treino.loc[b < p1, TARGET].mean()],
        ["Acima do percentil 99 (> %.0f)" % p99, int((b > p99).sum()), 100 * (b > p99).mean(),
         100 * treino.loc[b > p99, TARGET].mean()],
        ["IMC > 60", int((b > 60).sum()), 100 * (b > 60).mean(), 100 * treino.loc[b > 60, TARGET].mean()],
        ["IMC > 70", int((b > 70).sum()), 100 * (b > 70).mean(), 100 * treino.loc[b > 70, TARGET].mean()],
        ["IMC < 15", int((b < 15).sum()), 100 * (b < 15).mean(), 100 * treino.loc[b < 15, TARGET].mean()],
        ["Demais registros (dentro de [p1; p99])", int(((b >= p1) & (b <= p99)).sum()),
         100 * ((b >= p1) & (b <= p99)).mean(), 100 * treino.loc[(b >= p1) & (b <= p99), TARGET].mean()],
    ], columns=["Critério (conjunto de treino)", "Registros", "% do treino", "% com histórico cardíaco"])
    out.to_csv(AQUI / "sprint3_outliers_imc.csv", index=False)
    print(out.round(2).to_string(index=False)); print("p1/p99:", p1, p99)

    assim = pd.DataFrame({c: {"média": treino[c].mean(), "mediana": treino[c].median(),
                              "% zeros": 100 * (treino[c] == 0).mean(), "% igual a 30": 100 * (treino[c] == 30).mean(),
                              "assimetria": treino[c].skew(), "assimetria após log1p": np.log1p(treino[c]).skew()}
                          for c in ["BMI", "PhysHlth", "MentHlth"]}).T
    assim.loc["BMI", ["% zeros", "% igual a 30"]] = np.nan
    assim.loc["BMI", "assimetria após log1p"] = np.log1p(treino.BMI).skew()
    assim.to_csv(AQUI / "sprint3_assimetria.csv")
    print(assim.round(3))

    # ------------------------------------------------ 3. selecao de atributos (evidencias no TREINO)
    mi = pd.Series(mutual_info_classif(treino[todos], treino[TARGET], discrete_features=True,
                                       random_state=SEED), index=todos)
    cor = treino[todos].corrwith(treino[TARGET])
    final_feats = ["HighBP", "HighChol", "BMI", "Smoker", "Stroke", "GenHlth", "Age", "Sex", "Income",
                   "DiffWalk", "PhysHlth", "Diabetes_012"]
    imp0 = pd.read_csv(AQUI / "importancia_arvore.csv", index_col=0)["importancia"]  # Sprint 2
    sel = pd.DataFrame({"Atributo": todos, "Informação mútua": mi.values, "Correlação com alvo": cor.values})
    sel["Importância árvore (Sprint 2)"] = sel.Atributo.map(imp0)
    sel["Decisão"] = np.where(sel.Atributo.isin(final_feats),
                              np.where(sel.Atributo.isin(BASE11), "mantido", "incluído"),
                              np.where(sel.Atributo.isin(BASE11), "removido (estava nos 11)", "não incluído"))
    sel = sel.sort_values("Informação mútua", ascending=False)
    sel.to_csv(AQUI / "sprint3_selecao_atributos.csv", index=False)
    print(sel.round(4).to_string(index=False))

    corr_feats = treino[final_feats].corr()
    pares = [(a, c, corr_feats.loc[a, c]) for i, a in enumerate(final_feats) for c in final_feats[i + 1:]]
    pares = pd.DataFrame(pares, columns=["A", "B", "r"]).sort_values("r", key=abs, ascending=False)
    pares.to_csv(AQUI / "sprint3_correlacao_pares.csv", index=False)
    print(pares.head(6).round(3).to_string(index=False))

    # ------------------------------------------------ 4. experimentos (ablacao cumulativa)
    d0 = split(df, BASE11)  # mesmos indices da Sprint 2
    assert list(d0[0].index) == list(tr_idx)
    f_sem = [c for c in BASE11 if c not in ("Education", "PhysActivity")]
    f_fin = final_feats

    def ds(feats):
        return treino[feats], treino[TARGET], teste[feats], teste[TARGET]

    L = []
    rodar("E0 Sprint 2 (11 atributos, sem tratamento)", dict(features=BASE11), ds(BASE11), L)
    rodar("E1 + limite do IMC (winsorização p1–p99)", dict(features=BASE11, winsor_bmi=True), ds(BASE11), L)
    rodar("E2 + remoção de Escolaridade e Atividade física", dict(features=f_sem, winsor_bmi=True), ds(f_sem), L)
    rodar("E3 + inclusão de DiffWalk, PhysHlth(log1p), Diabetes_012 (FINAL)",
          dict(features=f_fin, winsor_bmi=True, log_cols=["PhysHlth"]), ds(f_fin), L)
    abl = pd.DataFrame(L); abl.to_csv(AQUI / "sprint3_ablacao.csv", index=False)
    print(abl.round(4).to_string(index=False))

    # variantes sobre a configuracao final (teste de sensibilidade das decisoes)
    base_cfg = dict(features=f_fin, winsor_bmi=True, log_cols=["PhysHlth"])
    V = []
    rodar("Final", base_cfg, ds(f_fin), V)
    rodar("PhysHlth sem log1p", dict(base_cfg, log_cols=[]), ds(f_fin), V)
    rodar("IMC sem winsorização", dict(base_cfg, winsor_bmi=False), ds(f_fin), V)
    rodar("IMC em faixas da OMS (one-hot)", dict(base_cfg, winsor_bmi=False, bmi_oms=True), ds(f_fin), V)
    rodar("Faixa etária e Saúde geral em one-hot", dict(base_cfg, onehot=["Age", "GenHlth"]), ds(f_fin), V)
    rodar("Diabetes (0/1/2) em one-hot", dict(base_cfg, onehot=["Diabetes_012"]), ds(f_fin), V)
    f_sem_bmi = [c for c in f_fin if c != "BMI"]
    rodar("Sem IMC", dict(features=f_sem_bmi, log_cols=["PhysHlth"]), ds(f_sem_bmi), V)
    f_ment = f_fin + ["MentHlth"]
    rodar("+ MentHlth (log1p)", dict(base_cfg, features=f_ment, log_cols=["PhysHlth", "MentHlth"]), ds(f_ment), V)
    f_todos = todos
    rodar("Todos os 21 atributos (log1p em PhysHlth/MentHlth)",
          dict(features=f_todos, winsor_bmi=True, log_cols=["PhysHlth", "MentHlth"]), ds(f_todos), V)
    var = pd.DataFrame(V); var.to_csv(AQUI / "sprint3_variantes.csv", index=False)
    print(var.round(4).to_string(index=False))

    # escalonamento (so afeta a regressao logistica; arvore e invariante)
    E = []
    for nome, esc in [("Sem escalonamento", "none"), ("MinMaxScaler", "minmax"),
                      ("RobustScaler", "robust"), ("StandardScaler (adotado)", "standard")]:
        r = metricas(montar(dict(base_cfg, scaler=esc), "logistica"), *ds(f_fin))
        E.append({"Escalonamento": nome, "Modelo": "Regressão Logística", **r})
    r = metricas(montar(dict(base_cfg), "arvore"), *ds(f_fin)); E.append({"Escalonamento": "Sem escalonamento", "Modelo": "Árvore de Decisão", **r})
    r = metricas(montar(dict(base_cfg, scaler_arvore=True), "arvore"), *ds(f_fin)); E.append({"Escalonamento": "StandardScaler", "Modelo": "Árvore de Decisão", **r})
    esc_df = pd.DataFrame(E); esc_df.to_csv(AQUI / "sprint3_escalonamento.csv", index=False)
    print(esc_df.round(4).to_string(index=False))

    # duplicatas: sensibilidade (remove duplicatas ANTES de dividir)
    dd = df.drop_duplicates().reset_index(drop=True)
    D = []
    for nome, feats, cfg in [("E0 Sprint 2", BASE11, dict(features=BASE11)), ("E3 Final", f_fin, base_cfg)]:
        Xtr, Xte, ytr, yte = split(dd, feats)
        rodar(nome + " — sem duplicatas", cfg, (Xtr, ytr, Xte, yte), D)
    dup = pd.DataFrame(D); dup.to_csv(AQUI / "sprint3_duplicatas.csv", index=False)
    print(dup.round(4).to_string(index=False))

    # validacao cruzada (5 folds, pre-processamento refeito em cada fold)
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)
    C = []
    for nome, feats, cfg in [("E0 Sprint 2", BASE11, dict(features=BASE11)), ("E3 Final", f_fin, base_cfg)]:
        for modelo, mn in [("arvore", "Árvore de Decisão"), ("logistica", "Regressão Logística")]:
            res = cross_validate(montar(cfg, modelo), df[feats], y, cv=cv, n_jobs=1,
                                 scoring=["f1", "roc_auc", "recall", "precision"])
            C.append({"Experimento": nome, "Modelo": mn,
                      **{f"{k}_media": res[f"test_{k}"].mean() for k in ["f1", "roc_auc", "recall", "precision"]},
                      **{f"{k}_dp": res[f"test_{k}"].std() for k in ["f1", "roc_auc", "recall", "precision"]}})
    cvd = pd.DataFrame(C); cvd.to_csv(AQUI / "sprint3_validacao_cruzada.csv", index=False)
    print(cvd.round(4).to_string(index=False))

    # importancia / coeficientes do modelo final
    pa = montar(base_cfg, "arvore").fit(*ds(f_fin)[:2]); pl = montar(base_cfg, "logistica").fit(*ds(f_fin)[:2])
    nomes_fin = pa[:-1].get_feature_names_out() if hasattr(pa[:-1], "get_feature_names_out") else pa["ct"].get_feature_names_out()
    pd.Series(pa["m"].feature_importances_, index=nomes_fin, name="importancia").sort_values(ascending=False).to_csv(AQUI / "sprint3_importancia_final.csv")
    pd.Series(pl["m"].coef_[0], index=nomes_fin, name="coeficiente").sort_values(key=abs, ascending=False).to_csv(AQUI / "sprint3_coeficientes_final.csv")

    # ------------------------------------------------ 5. figuras
    plt.rcParams.update({"font.size": 10})
    # 5.1 outliers IMC
    fig, ax = plt.subplots(1, 3, figsize=(13, 4))
    ax[0].hist(b, bins=np.arange(10, 100, 2), color="#1f77b4", edgecolor="white")
    ax[0].set_yscale("log"); ax[0].axvline(p1, color="#d62728", ls="--"); ax[0].axvline(p99, color="#d62728", ls="--")
    ax[0].set_title("IMC original (eixo Y em log)"); ax[0].set_xlabel("IMC"); ax[0].set_ylabel("Pessoas")
    ax[0].text(p99 + 2, ax[0].get_ylim()[1] * 0.3, f"p1={p1:.0f}\np99={p99:.0f}", color="#d62728")
    bw = np.clip(b, p1, p99)
    ax[1].boxplot([b, bw], tick_labels=["Original", "Após winsorização"], whis=1.5, flierprops=dict(markersize=2, alpha=.3))
    ax[1].set_title("Boxplot do IMC (treino)"); ax[1].set_ylabel("IMC")
    ax[2].hist(bw, bins=np.arange(17, 52, 1), color="#2ca02c", edgecolor="white")
    ax[2].set_title("IMC após winsorização (p1–p99)"); ax[2].set_xlabel("IMC"); ax[2].set_ylabel("Pessoas")
    fig.tight_layout(); fig.savefig(FIG / "s3_01_outliers_imc.png", dpi=150); plt.close(fig)

    # 5.2 assimetria PhysHlth
    fig, ax = plt.subplots(1, 3, figsize=(13, 3.8))
    ax[0].hist(treino.PhysHlth, bins=np.arange(-.5, 31.5, 1), color="#1f77b4", edgecolor="white")
    ax[0].set_title("PhysHlth original (assimetria %.2f)" % treino.PhysHlth.skew()); ax[0].set_xlabel("Dias de saúde física ruim (30 dias)")
    ax[0].set_ylabel("Pessoas")
    lg = np.log1p(treino.PhysHlth)
    ax[1].hist(lg, bins=30, color="#2ca02c", edgecolor="white")
    ax[1].set_title("PhysHlth após log(1+x) (assimetria %.2f)" % lg.skew()); ax[1].set_xlabel("log(1 + dias)")
    taxa = treino.groupby(pd.cut(treino.PhysHlth, [-1, 0, 13, 29, 30], labels=["0", "1–13", "14–29", "30"]), observed=True)[TARGET].mean() * 100
    ax[2].bar(taxa.index.astype(str), taxa.values, color="#ff7f0e")
    ax[2].set_title("% com histórico cardíaco por faixa"); ax[2].set_xlabel("Dias de saúde física ruim"); ax[2].set_ylabel("%")
    fig.tight_layout(); fig.savefig(FIG / "s3_02_assimetria_physhlth.png", dpi=150); plt.close(fig)

    # 5.3 selecao
    s = sel.sort_values("Informação mútua")
    cores = s["Decisão"].map({"mantido": "#1f77b4", "incluído": "#2ca02c", "removido (estava nos 11)": "#d62728",
                              "não incluído": "#9e9e9e"})
    fig, ax = plt.subplots(figsize=(9, 6.5))
    ax.barh([NOMES[a] for a in s.Atributo], s["Informação mútua"], color=cores)
    ax.set_xlabel("Informação mútua com o alvo (treino)"); ax.set_title("Seleção de atributos")
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color="#1f77b4", label="mantido"), Patch(color="#2ca02c", label="incluído"),
                       Patch(color="#d62728", label="removido (estava nos 11)"), Patch(color="#9e9e9e", label="não incluído")],
              loc="lower right")
    fig.tight_layout(); fig.savefig(FIG / "s3_03_selecao_atributos.png", dpi=150); plt.close(fig)

    # 5.4 correlacao
    cols = final_feats + [TARGET]
    cm = treino[cols].copy(); cm["PhysHlth"] = np.log1p(cm["PhysHlth"]); cm["BMI"] = np.clip(cm.BMI, p1, p99)
    cc = cm.corr()
    fig, ax = plt.subplots(figsize=(8.5, 7))
    im = ax.imshow(cc, cmap="RdBu_r", vmin=-1, vmax=1)
    lab = [NOMES.get(c, "Alvo (doença cardíaca)") for c in cols]
    ax.set_xticks(range(len(cols)), lab, rotation=60, ha="right"); ax.set_yticks(range(len(cols)), lab)
    for i in range(len(cols)):
        for j in range(len(cols)):
            ax.text(j, i, f"{cc.iloc[i, j]:.2f}", ha="center", va="center", fontsize=7,
                    color="white" if abs(cc.iloc[i, j]) > .6 else "black")
    fig.colorbar(im, ax=ax, shrink=.8); ax.set_title("Correlação de Pearson — atributos finais (treino)")
    fig.tight_layout(); fig.savefig(FIG / "s3_04_correlacao_final.png", dpi=150); plt.close(fig)

    # 5.5 antes x depois
    e0 = abl[abl.Experimento.str.startswith("E0")].set_index("Modelo")
    e3 = abl[abl.Experimento.str.startswith("E3")].set_index("Modelo")
    mets = ["Precisao", "Recall", "F1", "ROC_AUC"]
    fig, ax = plt.subplots(1, 2, figsize=(12, 4.2), sharey=True)
    for a, m in zip(ax, ["Árvore de Decisão", "Regressão Logística"]):
        x = np.arange(len(mets)); w = .38
        v0 = [e0.loc[m, k] * 100 for k in mets]; v3 = [e3.loc[m, k] * 100 for k in mets]
        a.bar(x - w / 2, v0, w, label="Sprint 2 (E0)", color="#9e9e9e"); a.bar(x + w / 2, v3, w, label="Sprint 3 (E3)", color="#1f77b4")
        for xi, (p, q) in enumerate(zip(v0, v3)):
            a.text(xi - w / 2, p + 1, f"{p:.1f}", ha="center", fontsize=8); a.text(xi + w / 2, q + 1, f"{q:.1f}", ha="center", fontsize=8)
        a.set_xticks(x, ["Precisão", "Recall", "F1", "ROC AUC"]); a.set_title(m); a.set_ylim(0, 100)
    ax[0].set_ylabel("%"); ax[0].legend(loc="upper left")
    fig.tight_layout(); fig.savefig(FIG / "s3_05_comparacao_antes_depois.png", dpi=150); plt.close(fig)

    # 5.6 escalonamento
    num = ["BMI", "GenHlth", "Age", "Income", "PhysHlth"]
    t = pd.DataFrame({"BMI": np.clip(treino.BMI, p1, p99), "GenHlth": treino.GenHlth, "Age": treino.Age,
                      "Income": treino.Income, "PhysHlth": np.log1p(treino.PhysHlth)})
    z = pd.DataFrame(StandardScaler().fit_transform(t), columns=num)
    fig, ax = plt.subplots(1, 2, figsize=(11, 3.8))
    ax[0].boxplot([t[c] for c in num], tick_labels=[NOMES[c] for c in num]); ax[0].set_title("Antes (escalas diferentes)")
    ax[1].boxplot([z[c] for c in num], tick_labels=[NOMES[c] for c in num]); ax[1].set_title("Depois (StandardScaler: média 0, desvio 1)")
    for a in ax: a.tick_params(axis="x", rotation=15)
    fig.tight_layout(); fig.savefig(FIG / "s3_06_escalonamento.png", dpi=150); plt.close(fig)
    print("OK")


if __name__ == "__main__":
    main(sys.argv[1])
