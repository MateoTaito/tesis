#!/usr/bin/env python3
"""Análisis del experimento definitivo (ABM evasión tributaria, NetLogo).

Lee los CSV slim versionados en server_runs/data/slim/ y produce:
  - tablas CSV de resumen, colapso, bimodalidad, contrastes, ANOVA y correlaciones
  - figuras PNG 250 dpi en Resultados_experimentos/Exp_definitivo/

No ejecuta NetLogo ni modifica datos. Uso:
  Resultados_experimentos/venv/bin/python Resultados_experimentos/Exp_definitivo/analizar_definitivo.py
"""
from __future__ import annotations

import json
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
import seaborn as sns
from scipy import stats
from sklearn.mixture import GaussianMixture
from diptest import diptest

warnings.filterwarnings("ignore")

# -----------------------------------------------------------------------------
# Rutas y constantes
# -----------------------------------------------------------------------------
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
SLIM = REPO / "server_runs" / "data" / "slim"
OUT = HERE

META_ROWS = 6
STEP = 100
THRESH_COLAPSO = 0.15
HOLD_COLAPSO = 2000
UMBRAL_TECHO = 0.90
UMBRAL_BAJO = 0.35

COLORS = {"random": "#1f77b4", "strategic": "#2ca02c", "income-level": "#ff7f0e"}
LABELS = {"random": "Aleatoria", "strategic": "Estratégica", "income-level": "Nivel de ingreso"}
HORIZONS = {"50k": 50000, "100k": 100000}

RENAME = {
    "[run number]": "run",
    "[step]": "step",
    "actual-audit-rate": "rate",
    "period-frauds": "pf",
    "tax-payer-audit-selection": "strategy",
    "mean [pct-income-report] of tax-payers": "pir",
    "mean [risk-aversion] of tax-payers": "pra",
    "PIAR_10000": "piar_10000",
    "PRA_10000": "pra_10000",
    "acum_frauds_detected": "detected",
    "acum_frauds_perpretated": "perpetrated",
    "acum_frauds_perpretated_all_ags": "perpetrated_all",
    "SS_PIAR": "ss_piar",
    "SS_RA": "ss_ra",
    "count tax-payers with [sum fraud-detect-hist > 0] / count tax-payers": "signal",
    "mean [fiscal-risk-score] of tax-payers": "fiscal_risk",
    "nr-tax-payers": "n_taxpayers",
    "nr-auditors": "n_auditors",
    "tax-rate": "tax_rate",
    "penalty-rate": "penalty_rate",
    "learning-rate": "learning_rate",
    "initial-Risk-aversion": "initial_ra",
    "treshold-influence-income": "threshold",
    "institutional-memory": "inst_memory",
    "audit-noise": "audit_noise",
    "max-nr-simulated-steps": "max_steps",
    "batch": "batch",
}

NUMCOLS = [
    "run", "step", "rate", "pf", "pir", "pra", "piar_10000", "pra_10000",
    "detected", "perpetrated", "perpetrated_all", "ss_piar", "ss_ra",
    "signal", "fiscal_risk", "n_taxpayers", "n_auditors", "tax_rate",
    "penalty_rate", "learning_rate", "initial_ra", "threshold",
    "inst_memory", "audit_noise", "max_steps",
]


# -----------------------------------------------------------------------------
# Carga y validación
# -----------------------------------------------------------------------------
def load_slim(fname: str, source: str) -> pd.DataFrame:
    df = pd.read_csv(SLIM / fname, skiprows=META_ROWS, low_memory=False)
    df.columns = [str(c).strip() for c in df.columns]
    df = df.rename(columns=RENAME)
    for c in NUMCOLS:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce")
    df["strategy"] = df["strategy"].astype(str)
    df["batch"] = df["batch"].astype(str)
    df["rate"] = df["rate"].round(4)
    df["pf"] = df["pf"].astype(int)
    df["run"] = df["run"].astype(int)
    # OJO: merge_batches.py renumera [run number] POR CELDA. El identificador
    # único de run es (batch, run, rate, pf, strategy), no [run number] solo.
    df["run_key"] = (
        df["batch"] + "|" + df["run"].astype(str) + "|"
        + df["rate"].map(lambda v: f"{v:.4f}") + "|"
        + df["pf"].astype(str) + "|" + df["strategy"]
    )
    df["source"] = source
    return df


def load_all() -> dict[str, pd.DataFrame]:
    return {
        "strategic_50k": load_slim("strategic_50k_down100.csv", "strategic_50k"),
        "conflictivos_100k": load_slim("conflictivos_100k_down100.csv", "conflictivos_100k"),
        "controles_50k": load_slim("controles_50k_down100.csv", "controles_50k"),
        "random_50k": load_slim("random_50k_down100.csv", "random_50k_final"),
        "income_50k": load_slim("income_50k_down100.csv", "income_50k_final"),
    }


def check_integrity(data: dict[str, pd.DataFrame]) -> pd.DataFrame:
    rows: list[dict] = []

    def add(check: str, ok: bool, detail: str) -> None:
        rows.append({"chequeo": check, "ok": bool(ok), "detalle": detail})

    expected = {
        "strategic_50k": 30,
        "conflictivos_100k": 30,
        "controles_50k": 5,
        "random_50k": 30,
        "income_50k": 15,
    }
    expected_rows = {
        "strategic_50k": 501,
        "conflictivos_100k": 1001,
        "controles_50k": 501,
        "random_50k": 1,
        "income_50k": 1,
    }

    for key, df in data.items():
        nruns = df.groupby(["strategy", "pf", "rate"])["run_key"].nunique()
        exp = expected[key]
        add(
            f"{key}: N por celda",
            bool((nruns == exp).all()),
            f"min={nruns.min()}, max={nruns.max()}, esperado={exp}, celdas={len(nruns)}",
        )
        dup = int(df.duplicated(["run_key", "step"]).sum())
        add(f"{key}: duplicados (run_key, step)", dup == 0, f"duplicados={dup}")
        nrows = df.groupby("run_key").size()
        add(
            f"{key}: filas por run",
            bool((nrows == expected_rows[key]).all()),
            f"min={nrows.min()}, max={nrows.max()}, esperado={expected_rows[key]}",
        )
        nan = int(df[["pir", "pra", "signal", "detected"]].isna().sum().sum())
        add(f"{key}: NaN en métricas clave", nan == 0, f"NaN={nan}")
        rng = (df["pir"].min(), df["pir"].max())
        add(
            f"{key}: PIR en [0,1]",
            bool(rng[0] >= 0 and rng[1] <= 1),
            f"min={rng[0]:.6f}, max={rng[1]:.6f}",
        )
        steps = df.groupby("run_key")["step"].agg(["min", "max", "nunique"])
        if expected_rows[key] == 1:
            grid_ok = bool((steps["min"] == steps["max"]).all()
                           and (steps["nunique"] == 1).all())
        else:
            grid_ok = bool((steps["min"] == 0).all()
                           and (steps["nunique"] == expected_rows[key]).all())
        add(
            f"{key}: grilla de steps",
            grid_ok,
            f"min={steps['min'].min()}, max={steps['max'].max()}, pasos únicos={steps['nunique'].min()}–{steps['nunique'].max()}",
        )
        finals = df.groupby("run_key")["step"].max()
        add(
            f"{key}: step final presente",
            bool((finals == finals.iloc[0]).all()),
            f"finales únicos={sorted(finals.unique())}",
        )
        const_cols = ["n_taxpayers", "n_auditors", "tax_rate", "penalty_rate",
                      "learning_rate", "initial_ra", "threshold", "inst_memory",
                      "audit_noise", "max_steps"]
        cvals = {c: sorted(df[c].dropna().unique().tolist()) for c in const_cols if c in df}
        add(
            f"{key}: parámetros fijos",
            all(len(v) == 1 for v in cvals.values()),
            "; ".join(f"{c}={v}" for c, v in cvals.items()),
        )

    # El modelo escribe PIAR_10000 con un rezago de una fila: vale 0 en step=10000
    # y recién en step=10100 toma el PIR de 10000. Se usa PIR observado en 10k.
    s = data["strategic_50k"]
    p10 = s.loc[s["step"] == 10000, "piar_10000"]
    p101 = s.loc[s["step"] == 10100, ["run_key", "piar_10000"]].set_index("run_key")["piar_10000"]
    obs10 = s.loc[s["step"] == 10000].set_index("run_key")["pir"]
    lag_ok = bool(np.allclose(p101.sort_index().values, obs10.sort_index().values, atol=1e-12))
    add("PIAR_10000 rezagado una fila", bool((p10 == 0).all() and lag_ok),
        f"step=10000 todo cero={bool((p10 == 0).all())}; step=10100 = PIR(10000)={lag_ok}")

    # 50k y 100k son corridas independientes: no comparten PIR inicial.
    a0 = set(np.round(data["strategic_50k"].loc[data["strategic_50k"]["step"] == 0, "pir"].values, 10))
    b0 = set(np.round(data["conflictivos_100k"].loc[data["conflictivos_100k"]["step"] == 0, "pir"].values, 10))
    add("50k vs 100k: corridas independientes", len(a0 & b0) == 0,
        f"PIR(t=0) en común={len(a0 & b0)} (n50={len(a0)}, n100={len(b0)})")

    # Consistencia controles N=5 vs final-only N=30/15.
    maxdiff = 0.0
    for strat, key in [("random", "random_50k"), ("income-level", "income_50k")]:
        c = data["controles_50k"]
        c = c[(c["strategy"] == strat) & (c["step"] == 50000)]
        f = data[key]
        cm = c.groupby(["rate", "pf"])["pir"].mean()
        fm = f.groupby(["rate", "pf"])["pir"].mean()
        maxdiff = max(maxdiff, float((cm - fm).abs().max()))
    add("Controles N=5 vs final N=30/15", maxdiff < 0.02,
        f"máxima diferencia de medias={maxdiff:.4f}")

    # SS_PIAR no es una métrica de estado estacionario válida: es un tick.
    ss = data["strategic_50k"]["ss_piar"]
    add("SS_PIAR no usado", True,
        f"rango={ss.min():.0f}–{ss.max():.0f}; no es PIR ni se usa como detector")

    out = pd.DataFrame(rows)
    out.to_csv(OUT / "integridad.csv", index=False)
    bad = out.loc[~out["ok"], "chequeo"].tolist()
    if bad:
        raise RuntimeError("Fallaron chequeos de integridad: " + "; ".join(bad))
    return out


# -----------------------------------------------------------------------------
# Utilidades estadísticas
# -----------------------------------------------------------------------------
def summary_stats(x) -> dict:
    x = np.asarray(x, dtype=float)
    x = x[np.isfinite(x)]
    n = len(x)
    if n == 0:
        return {k: np.nan for k in
                ["n", "media", "sd", "se", "ic95_low", "ic95_high", "mediana",
                 "min", "max", "iqr", "frac_bajo", "frac_medio", "frac_techo"]}
    mean = x.mean()
    sd = x.std(ddof=1) if n > 1 else 0.0
    se = sd / np.sqrt(n) if n > 0 else np.nan
    tq = stats.t.ppf(0.975, n - 1) if n > 1 else np.nan
    return {
        "n": n,
        "media": mean,
        "sd": sd,
        "se": se,
        "ic95_low": mean - tq * se if n > 1 else np.nan,
        "ic95_high": mean + tq * se if n > 1 else np.nan,
        "mediana": float(np.median(x)),
        "min": float(x.min()),
        "max": float(x.max()),
        "iqr": float(np.percentile(x, 75) - np.percentile(x, 25)),
        "frac_bajo": float((x < UMBRAL_BAJO).mean()),
        "frac_medio": float(((x >= UMBRAL_BAJO) & (x <= UMBRAL_TECHO)).mean()),
        "frac_techo": float((x > UMBRAL_TECHO).mean()),
    }


def holm_adjust(pvals) -> np.ndarray:
    p = np.asarray(pvals, dtype=float)
    m = len(p)
    adj = np.full(m, np.nan)
    order = np.argsort(p)
    prev = 0.0
    for rank, idx in enumerate(order):
        val = (m - rank) * p[idx]
        val = max(val, prev)
        adj[idx] = min(1.0, val)
        prev = adj[idx]
    return adj


def bh_adjust(pvals) -> np.ndarray:
    p = np.asarray(pvals, dtype=float)
    m = len(p)
    order = np.argsort(p)
    adj = np.empty(m)
    prev = 1.0
    for rank in range(m - 1, -1, -1):
        idx = order[rank]
        val = p[idx] * m / (rank + 1)
        val = min(val, prev)
        adj[idx] = val
        prev = val
    return adj


def cohen_d(a, b) -> float:
    a = np.asarray(a, float)
    b = np.asarray(b, float)
    na, nb = len(a), len(b)
    sp2 = ((na - 1) * a.var(ddof=1) + (nb - 1) * b.var(ddof=1)) / (na + nb - 2)
    if sp2 <= 0:
        return np.nan
    return float((a.mean() - b.mean()) / np.sqrt(sp2))


def partial_spearman(x, y, z):
    """Spearman parcial de x,y controlando z (residuos de rangos)."""
    x, y, z = map(lambda v: np.asarray(v, float), (x, y, z))
    m = np.isfinite(x) & np.isfinite(y) & np.isfinite(z)
    x, y, z = x[m], y[m], z[m]
    rx, ry, rz = stats.rankdata(x), stats.rankdata(y), stats.rankdata(z)
    A = np.column_stack([np.ones(len(z)), rz])
    rx_res = rx - A @ np.linalg.lstsq(A, rx, rcond=None)[0]
    ry_res = ry - A @ np.linalg.lstsq(A, ry, rcond=None)[0]
    r, p = stats.pearsonr(rx_res, ry_res)
    return float(r), float(p), len(x)


def run_level(df: pd.DataFrame, final_step: int,
              win_lo: int | None = None, win_hi: int | None = None,
              snap_step: int | None = None) -> pd.DataFrame:
    cols = ["run_key", "strategy", "pf", "rate", "pir", "pra", "signal",
            "detected", "perpetrated", "fiscal_risk", "piar_10000"]
    f = df.loc[df["step"] == final_step, cols].copy()
    if win_lo is not None:
        w = (df.loc[(df["step"] >= win_lo) & (df["step"] <= win_hi)]
             .groupby("run_key")
             .agg(pir_window=("pir", "mean"), n_window=("pir", "size")))
        f = f.merge(w, on="run_key", how="left")
    if snap_step is not None:
        sn = (df.loc[df["step"] == snap_step, ["run_key", "pir"]]
              .rename(columns={"pir": f"pir_{snap_step // 1000}k"}))
        f = f.merge(sn, on="run_key", how="left")
    f["detection_rate"] = f["detected"] / (500.0 * (final_step / 1000.0))
    return f


# -----------------------------------------------------------------------------
# Curva de fase
# -----------------------------------------------------------------------------
def build_phase(data: dict[str, pd.DataFrame]):
    specs = [
        ("50k", "strategic_50k", "strategic", 50000, 30000, 50000, "strategic_50k_N30"),
        ("50k", "random_50k", "random", 50000, None, None, "random_50k_final_N30"),
        ("50k", "income_50k", "income-level", 50000, None, None, "income_50k_final_N15"),
        ("100k", "conflictivos_100k", "strategic", 100000, 80000, 100000, "conflictivos_100k_N30"),
    ]
    rows = []
    runlevels = {}
    for horizon, key, strat, final, lo, hi, label in specs:
        df = data[key]
        df = df[df["strategy"] == strat]
        rl = run_level(df, final, lo, hi, snap_step=10000)
        runlevels[(horizon, label)] = rl
        for (pf, rate), g in rl.groupby(["pf", "rate"]):
            s = summary_stats(g["pir"])
            rows.append({"horizonte": horizon, "fuente": label, "estrategia": strat,
                         "pf": int(pf), "rate": float(rate), "metrica": "final", **s})
            if lo is not None:
                s2 = summary_stats(g["pir_window"])
                rows.append({"horizonte": horizon, "fuente": label, "estrategia": strat,
                             "pf": int(pf), "rate": float(rate), "metrica": "ventana", **s2})

    # Controles per-step N=5: solo para chequear la ventana 30k-50k.
    c = data["controles_50k"]
    for strat in ["random", "income-level"]:
        rl = run_level(c[c["strategy"] == strat], 50000, 30000, 50000)
        runlevels[("50k", f"control_{strat}_N5")] = rl
        for (pf, rate), g in rl.groupby(["pf", "rate"]):
            for metrica, col in [("final", "pir"), ("ventana", "pir_window")]:
                s = summary_stats(g[col])
                rows.append({"horizonte": "50k", "fuente": f"control_{strat}_N5",
                             "estrategia": strat, "pf": int(pf), "rate": float(rate),
                             "metrica": metrica, **s})
    phase = pd.DataFrame(rows)
    phase.to_csv(OUT / "resumen_fase.csv", index=False)

    # Tabla compacta de estados (solo finales).
    est = phase[phase["metrica"] == "final"].copy()
    est.to_csv(OUT / "estados_finales.csv", index=False)
    return phase, runlevels


# -----------------------------------------------------------------------------
# Colapso
# -----------------------------------------------------------------------------
def detect_collapse(g: pd.DataFrame) -> float:
    g = g.sort_values("step")
    y = g["pir"].values
    steps = g["step"].values
    k = HOLD_COLAPSO // STEP + 1
    if len(y) < k:
        return np.nan
    for i in range(len(y) - k + 1):
        if np.all(y[i:i + k] < THRESH_COLAPSO):
            return float(steps[i])
    return np.nan


def km_median(times, events, horizon: float) -> float:
    times = np.asarray(times, float)
    events = np.asarray(events, int)
    event_times = np.sort(np.unique(times[events == 1]))
    S = 1.0
    for t in event_times:
        at_risk = int(np.sum(times >= t))
        d = int(np.sum((times == t) & (events == 1)))
        if at_risk > 0:
            S *= (1.0 - d / at_risk)
        if S <= 0.5:
            return float(t)
    return np.nan


def build_collapse(data: dict[str, pd.DataFrame]):
    rows = []
    for horizon, key, final in [("50k", "strategic_50k", 50000),
                                 ("100k", "conflictivos_100k", 100000)]:
        df = data[key]
        for (rate, pf), g in df.groupby(["rate", "pf"]):
            for run_key, gr in g.groupby("run_key"):
                t = detect_collapse(gr)
                rows.append({"horizonte": horizon, "rate": float(rate), "pf": int(pf),
                             "run_key": run_key, "t_colapso": t,
                             "evento": int(np.isfinite(t)), "t_censura": final})
    per_run = pd.DataFrame(rows)
    per_run.to_csv(OUT / "colapso_por_run.csv", index=False)

    out = []
    for (horizon, rate, pf), g in per_run.groupby(["horizonte", "rate", "pf"]):
        ev = g[g["evento"] == 1]["t_colapso"]
        out.append({
            "horizonte": horizon, "rate": float(rate), "pf": int(pf),
            "n": len(g), "eventos": len(ev), "frac_colapso": len(ev) / len(g),
            "mediana_t": ev.median() if len(ev) else np.nan,
            "q25_t": ev.quantile(0.25) if len(ev) else np.nan,
            "q75_t": ev.quantile(0.75) if len(ev) else np.nan,
            "min_t": ev.min() if len(ev) else np.nan,
            "max_t": ev.max() if len(ev) else np.nan,
            "mediana_km": km_median(g["t_colapso"].fillna(g["t_censura"]),
                                    g["evento"], g["t_censura"].max()),
            "n_censurados": int((g["evento"] == 0).sum()),
        })
    summary = pd.DataFrame(out).sort_values(["horizonte", "pf", "rate"])
    summary.to_csv(OUT / "colapso_resumen.csv", index=False)
    return per_run, summary


# -----------------------------------------------------------------------------
# Bimodalidad
# -----------------------------------------------------------------------------
def gmm_tests(x) -> dict:
    x = np.asarray(x, float)
    X = x.reshape(-1, 1)
    gm1 = GaussianMixture(1, covariance_type="full", n_init=10, random_state=0).fit(X)
    gm2 = GaussianMixture(2, covariance_type="full", n_init=50, random_state=0).fit(X)
    bic1, bic2 = gm1.bic(X), gm2.bic(X)
    mus = gm2.means_.ravel()
    sds = np.sqrt(gm2.covariances_.ravel())
    ws = gm2.weights_.ravel()
    order = np.argsort(mus)
    mu_low, mu_high = mus[order]
    sd_low, sd_high = sds[order]
    w_low, w_high = ws[order]
    pooled = np.sqrt((sd_low ** 2 + sd_high ** 2) / 2)
    sep = abs(mu_high - mu_low) / pooled if pooled > 0 else np.nan
    return {
        "bic1": float(bic1), "bic2": float(bic2),
        "delta_bic": float(bic1 - bic2),
        "mu_low": float(mu_low), "mu_high": float(mu_high),
        "sd_low": float(sd_low), "sd_high": float(sd_high),
        "w_low": float(w_low), "w_high": float(w_high),
        "separacion": float(sep),
    }


def build_bimodality(data: dict[str, pd.DataFrame]):
    rows = []
    for horizon, key, final, low_max in [
        ("50k", "strategic_50k", 50000, 0.025),
        ("100k", "conflictivos_100k", 100000, 0.025),
    ]:
        df = data[key]
        fin = df[df["step"] == final]
        for (rate, pf), g in fin.groupby(["rate", "pf"]):
            x = g["pir"].values
            dip, p = diptest(x)
            gm = gmm_tests(x)
            med = float(np.median(x))
            iqr = float(np.percentile(x, 75) - np.percentile(x, 25))
            rango = float(x.max() - x.min())
            row = {
                "horizonte": horizon, "rate": float(rate), "pf": int(pf), "n": len(x),
                "media": float(x.mean()), "sd": float(x.std(ddof=1)), "mediana": med,
                "iqr": iqr, "rango": rango, "dip": float(dip), "dip_p": float(p),
                "en_holm": bool(rate <= low_max + 1e-9), **gm,
            }
            rows.append(row)
    b = pd.DataFrame(rows)
    # Holm dentro de cada horizonte, solo celdas de baja cobertura.
    b["dip_p_holm"] = np.nan
    for horizon, g in b.groupby("horizonte"):
        idx = g.index[g["en_holm"]]
        b.loc[idx, "dip_p_holm"] = holm_adjust(b.loc[idx, "dip_p"].values)
    # Banderas de artefacto.
    b["flag_techo"] = (b["mediana"] > 0.95) & (b["rango"] < 0.03)
    b["flag_outlier_techo"] = ((b["mediana"] > 0.90) & (b["rango"] < 0.10)
                               & (b[["w_low", "w_high"]].min(axis=1) < 0.10))
    b["flag_outlier"] = b[["w_low", "w_high"]].min(axis=1) < 0.10
    interp = []
    for _, r in b.iterrows():
        if r["flag_techo"]:
            interp.append("artefacto de techo: rango <3 pp; dip sensible a micro-gaps")
        elif r["flag_outlier_techo"]:
            interp.append("outlier aislado en celda techo; no es bimodalidad sustantiva")
        elif r["flag_outlier"]:
            interp.append("componente minoritaria <10%; evidencia no concluyente")
        elif (r["dip_p_holm"] < 0.05) and (r["delta_bic"] > 10) and (r["separacion"] > 1.2):
            interp.append("bimodalidad consistente (dip Holm + GMM)")
        elif (r["delta_bic"] > 10) and (r["separacion"] > 1.2):
            interp.append("mezcla GMM fuerte; dip no significativo tras Holm")
        else:
            interp.append("sin evidencia de bimodalidad")
    b["interpretacion"] = interp
    b.to_csv(OUT / "bimodalidad.csv", index=False)
    return b


# -----------------------------------------------------------------------------
# Contrastes y ANOVA
# -----------------------------------------------------------------------------
def build_contrasts(data: dict[str, pd.DataFrame]):
    s = data["strategic_50k"]
    r = data["random_50k"]
    inc = data["income_50k"]
    s = s[s["step"] == 50000]
    rows = []
    for (rate, pf), a in s.groupby(["rate", "pf"]):
        b = r[(r["rate"] == rate) & (r["pf"] == pf)]["pir"]
        c = inc[(inc["rate"] == rate) & (inc["pf"] == pf)]["pir"]
        x, y = a["pir"].values, b.values
        t, p = stats.ttest_ind(x, y, equal_var=False)
        u, pu = stats.mannwhitneyu(x, y, alternative="two-sided")
        lev = stats.levene(x, y, center="median")
        lev_i = stats.levene(x, c.values, center="median")
        d = cohen_d(x, y)
        cliff = 2 * u / (len(x) * len(y)) - 1
        rows.append({
            "rate": float(rate), "pf": int(pf), "n_s": len(x), "n_r": len(y),
            "n_i": len(c),
            "media_s": x.mean(), "media_r": y.mean(), "media_i": c.mean(),
            "dif": x.mean() - y.mean(),
            "sd_s": x.std(ddof=1), "sd_r": y.std(ddof=1), "sd_i": c.std(ddof=1),
            "sd_ratio": x.std(ddof=1) / y.std(ddof=1) if y.std(ddof=1) > 0 else np.nan,
            "cohen_d": d, "cliff_delta": cliff,
            "welch_t": t, "welch_p": p, "mw_U": u, "mw_p": pu,
            "levene_W": lev.statistic, "levene_p": lev.pvalue,
            "levene_income_W": lev_i.statistic, "levene_income_p": lev_i.pvalue,
        })
    c = pd.DataFrame(rows)
    c["welch_p_bh"] = bh_adjust(c["welch_p"])
    c["mw_p_bh"] = bh_adjust(c["mw_p"])
    c.to_csv(OUT / "contrastes.csv", index=False)
    return c


def welch_anova_oneway(df: pd.DataFrame, groupcol: str, ycol: str = "pir"):
    """ANOVA de Welch: igualdad de medias con varianzas desiguales.

    Devuelve (F, df1, df2, p). Si algún grupo tiene varianza nula, el
    estadístico no está definido y se devuelve NaN.
    """
    groups = [g[ycol].values for _, g in df.groupby(groupcol)]
    k = len(groups)
    n = np.array([len(g) for g in groups], dtype=float)
    means = np.array([g.mean() for g in groups])
    variances = np.array([g.var(ddof=1) for g in groups])
    if np.any(variances <= 0):
        return np.nan, np.nan, np.nan, np.nan
    w = n / variances
    W = w.sum()
    grand = (w * means).sum() / W
    num = (w * (means - grand) ** 2).sum() / (k - 1)
    den = 1 + (2 * (k - 2) / (k ** 2 - 1)) * (
        ((1 - w / W) ** 2) / (n - 1)).sum()
    df1 = k - 1
    df2 = (k ** 2 - 1) / (
        3 * (((1 - w / W) ** 2) / (n - 1)).sum())
    F = num / den
    return F, df1, df2, stats.f.sf(F, df1, df2)


def brown_forsythe_oneway(df: pd.DataFrame, groupcol: str, ycol: str = "pir"):
    """ANOVA de Brown-Forsythe: igualdad de medias robusta a varianzas desiguales.

    Devuelve (F, df1, df2, p). Reemplaza el MSE pooled por una combinación
    de las varianzas grupales, con gl de Satterthwaite.
    """
    groups = [g[ycol].values for _, g in df.groupby(groupcol)]
    k = len(groups)
    n = np.array([len(g) for g in groups], dtype=float)
    N = n.sum()
    means = np.array([g.mean() for g in groups])
    variances = np.array([g.var(ddof=1) for g in groups])
    grand = df[ycol].mean()
    ssb = (n * (means - grand) ** 2).sum()
    terms = (1 - n / N) * variances
    den = terms.sum()
    if den <= 0:
        return np.nan, np.nan, np.nan, np.nan
    df1 = k - 1
    df2 = den ** 2 / ((terms ** 2) / (n - 1)).sum()
    F = ssb / den
    return F, df1, df2, stats.f.sf(F, df1, df2)


def two_way_anova(df: pd.DataFrame, ycol: str = "pir"):
    y = df[ycol].values
    A = df["rate"]
    B = df["pf"]
    grand = y.mean()
    a_vals, b_vals = sorted(A.unique()), sorted(B.unique())
    n = len(y)
    cell = df.groupby(["rate", "pf"])[ycol].agg(["mean", "count"])
    ma = df.groupby("rate")[ycol].mean()
    mb = df.groupby("pf")[ycol].mean()

    SSA = sum((df["rate"] == ai).sum() * (ma[ai] - grand) ** 2 for ai in a_vals)
    SSB = sum((df["pf"] == bi).sum() * (mb[bi] - grand) ** 2 for bi in b_vals)
    SSAB = sum(
        cell.loc[(ai, bi), "count"] * (cell.loc[(ai, bi), "mean"] - ma[ai] - mb[bi] + grand) ** 2
        for ai in a_vals for bi in b_vals
    )
    SSE = sum(
        ((df.loc[(df["rate"] == ai) & (df["pf"] == bi), ycol]
          - cell.loc[(ai, bi), "mean"]) ** 2).sum()
        for ai in a_vals for bi in b_vals
    )
    SST = ((y - grand) ** 2).sum()
    dfA, dfB = len(a_vals) - 1, len(b_vals) - 1
    dfAB = dfA * dfB
    dfE = n - len(a_vals) * len(b_vals)
    MSE = SSE / dfE
    table = []
    for name, SS, dfv in [("rate", SSA, dfA), ("pf", SSB, dfB), ("rate×pf", SSAB, dfAB)]:
        MS = SS / dfv
        F = MS / MSE
        table.append({
            "efecto": name, "df": dfv, "SS": SS, "MS": MS, "F": F,
            "p": stats.f.sf(F, dfv, dfE),
            "eta2": SS / SST,
            "partial_eta2": SS / (SS + SSE),
            "omega2": (SS - dfv * MSE) / (SST + MSE),
        })
    table = pd.DataFrame(table)
    resid = y - df.groupby(["rate", "pf"])[ycol].transform("mean").values
    fitted = df.groupby(["rate", "pf"])[ycol].transform("mean").values
    sh = stats.shapiro(resid)
    lev_cells = stats.levene(*[g[ycol].values for _, g in df.groupby(["rate", "pf"])])
    lev_rate = stats.levene(*[g[ycol].values for _, g in df.groupby("rate")])
    lev_pf = stats.levene(*[g[ycol].values for _, g in df.groupby("pf")])
    sds = df.groupby(["rate", "pf"])[ycol].std()
    diag = {
        "n": n, "shapiro_W": sh.statistic, "shapiro_p": sh.pvalue,
        "skew": stats.skew(resid), "kurtosis": stats.kurtosis(resid),
        "levene_celdas_W": lev_cells.statistic, "levene_celdas_p": lev_cells.pvalue,
        "levene_rate_W": lev_rate.statistic, "levene_rate_p": lev_rate.pvalue,
        "levene_pf_W": lev_pf.statistic, "levene_pf_p": lev_pf.pvalue,
        "sd_min": sds.min(), "sd_max": sds.max(), "sd_ratio_max_min": sds.max() / sds.min(),
        "MSE": MSE, "resid_q01": np.quantile(resid, 0.01), "resid_q99": np.quantile(resid, 0.99),
    }
    return table, diag, resid, fitted


def build_anova(data: dict[str, pd.DataFrame]):
    out_tables, diags, robust = [], [], []
    for horizon, key, final in [("50k", "strategic_50k", 50000),
                                 ("100k", "conflictivos_100k", 100000)]:
        df = data[key]
        df = df[df["step"] == final]
        tab, diag, resid, fitted = two_way_anova(df)
        tab.insert(0, "horizonte", horizon)
        out_tables.append(tab)
        diag["horizonte"] = horizon
        diags.append(diag)
        # Robustez no paramétrica y paramétrica con varianzas desiguales.
        # El Mann-Whitney de PF se deja solo como demostración de que un
        # contraste marginal cancela la interacción rate x PF; no es evidencia.
        kw = stats.kruskal(*[g["pir"].values for _, g in df.groupby("rate")])
        fw, df1w, df2w, pw = welch_anova_oneway(df, "rate")
        fbf, df1bf, df2bf, pbf = brown_forsythe_oneway(df, "rate")
        mw = stats.mannwhitneyu(df.loc[df["pf"] == 1, "pir"],
                                df.loc[df["pf"] == 5, "pir"], alternative="two-sided")
        robust.append({"horizonte": horizon, "test": "Kruskal-Wallis rate",
                       "estadistico": kw.statistic, "p": kw.pvalue,
                       "detalle": f"{len(df['rate'].unique())} grupos"})
        robust.append({"horizonte": horizon, "test": "Welch ANOVA rate",
                       "estadistico": fw, "p": pw,
                       "detalle": f"df1={df1w:.0f}, df2={df2w:.1f}"})
        robust.append({"horizonte": horizon, "test": "Brown-Forsythe rate",
                       "estadistico": fbf, "p": pbf,
                       "detalle": f"df1={df1bf:.0f}, df2={df2bf:.1f}"})
        robust.append({"horizonte": horizon, "test": "Mann-Whitney PF1 vs PF5",
                       "estadistico": mw.statistic, "p": mw.pvalue,
                       "detalle": "marginal; cancela la interacción"})
    anova = pd.concat(out_tables, ignore_index=True)
    diag = pd.DataFrame(diags)
    robust = pd.DataFrame(robust)
    anova.to_csv(OUT / "anova.csv", index=False)
    diag.to_csv(OUT / "anova_diagnosticos.csv", index=False)
    robust.to_csv(OUT / "anova_robustez.csv", index=False)
    return anova, diag, robust


# -----------------------------------------------------------------------------
# Correlaciones
# -----------------------------------------------------------------------------
def build_correlations(data: dict[str, pd.DataFrame]):
    rows = []
    for horizon, key, final, snap in [
        ("50k", "strategic_50k", 50000, 10000),
        ("100k", "conflictivos_100k", 100000, 10000),
    ]:
        rl = run_level(data[key], final, snap_step=snap)
        variables = {
            "pir_10k": "PIR(t=10k)",
            "signal": "cobertura de señales",
            "pra": "PRA",
            "detection_rate": "tasa de detección",
            "fiscal_risk": "fiscal-risk-score",
        }
        for var, label in variables.items():
            x, y = rl["pir"].values, rl[var].values
            r, p = stats.pearsonr(x, y)
            rs, ps = stats.spearmanr(x, y)
            rows.append({"horizonte": horizon, "variable": var, "etiqueta": label,
                         "ambito": "global", "subgrupo": "todas", "n": len(x),
                         "pearson_r": r, "pearson_p": p,
                         "spearman_rho": rs, "spearman_p": ps})
            pr, pp, nn = partial_spearman(x, y, rl["rate"].values)
            rows.append({"horizonte": horizon, "variable": var, "etiqueta": label,
                         "ambito": "parcial_rate", "subgrupo": "controlando rate", "n": nn,
                         "pearson_r": np.nan, "pearson_p": np.nan,
                         "spearman_rho": pr, "spearman_p": pp})
            for pf, g in rl.groupby("pf"):
                rs2, ps2 = stats.spearmanr(g["pir"], g[var])
                rows.append({"horizonte": horizon, "variable": var, "etiqueta": label,
                             "ambito": "pf", "subgrupo": f"PF{int(pf)}", "n": len(g),
                             "pearson_r": np.nan, "pearson_p": np.nan,
                             "spearman_rho": rs2, "spearman_p": ps2})
            for rate, g in rl.groupby("rate"):
                rs3, ps3 = stats.spearmanr(g["pir"], g[var])
                rows.append({"horizonte": horizon, "variable": var, "etiqueta": label,
                             "ambito": "rate", "subgrupo": f"{rate:.3f}", "n": len(g),
                             "pearson_r": np.nan, "pearson_p": np.nan,
                             "spearman_rho": rs3, "spearman_p": ps3})
            for (rate, pf), g in rl.groupby(["rate", "pf"]):
                rs4, ps4 = stats.spearmanr(g["pir"], g[var])
                rows.append({"horizonte": horizon, "variable": var, "etiqueta": label,
                             "ambito": "celda", "subgrupo": f"{rate:.3f}/PF{int(pf)}", "n": len(g),
                             "pearson_r": np.nan, "pearson_p": np.nan,
                             "spearman_rho": rs4, "spearman_p": ps4})
    c = pd.DataFrame(rows)
    c.to_csv(OUT / "correlaciones.csv", index=False)
    return c


# -----------------------------------------------------------------------------
# 50k vs 100k
# -----------------------------------------------------------------------------
def build_50_vs_100(data: dict[str, pd.DataFrame], bimod: pd.DataFrame):
    b = data["conflictivos_100k"]
    f50 = b[b["step"] == 50000].set_index("run_key")
    f100 = b[b["step"] == 100000].set_index("run_key")
    paired = pd.DataFrame({
        "rate": f50["rate"], "pf": f50["pf"],
        "pir_50k": f50["pir"], "pir_100k": f100["pir"],
    }).reset_index()
    paired["delta"] = paired["pir_100k"] - paired["pir_50k"]
    paired["abs_delta"] = paired["delta"].abs()
    paired["estado_50k"] = np.where(paired["pir_50k"] > UMBRAL_TECHO, "techo",
                                    np.where(paired["pir_50k"] < UMBRAL_BAJO, "bajo", "medio"))
    paired["estado_100k"] = np.where(paired["pir_100k"] > UMBRAL_TECHO, "techo",
                                     np.where(paired["pir_100k"] < UMBRAL_BAJO, "bajo", "medio"))
    paired.to_csv(OUT / "pares_50k_100k.csv", index=False)

    # Comparación entre corridas independientes 50k vs 100k.
    s50 = data["strategic_50k"]
    s50 = s50[s50["step"] == 50000]
    rows = []
    for (rate, pf), g50 in s50.groupby(["rate", "pf"]):
        g100 = b[(b["step"] == 100000) & (b["rate"] == rate) & (b["pf"] == pf)]
        if len(g100) == 0:
            continue
        x, y = g50["pir"].values, g100["pir"].values
        mw = stats.mannwhitneyu(x, y, alternative="two-sided")
        ks = stats.ks_2samp(x, y)
        bb = bimod[(bimod["horizonte"] == "100k") & (bimod["rate"] == rate)
                   & (bimod["pf"] == pf)]
        b50 = bimod[(bimod["horizonte"] == "50k") & (bimod["rate"] == rate)
                    & (bimod["pf"] == pf)]
        rows.append({
            "rate": float(rate), "pf": int(pf), "n50": len(x), "n100": len(y),
            "media50": x.mean(), "media100": y.mean(),
            "sd50": x.std(ddof=1), "sd100": y.std(ddof=1),
            "mediana50": np.median(x), "mediana100": np.median(y),
            "frac_techo50": (x > UMBRAL_TECHO).mean(),
            "frac_techo100": (y > UMBRAL_TECHO).mean(),
            "mw_p": mw.pvalue, "ks_p": ks.pvalue,
            "delta_bic50": b50["delta_bic"].iloc[0] if len(b50) else np.nan,
            "delta_bic100": bb["delta_bic"].iloc[0] if len(bb) else np.nan,
        })
    comp = pd.DataFrame(rows)
    comp.to_csv(OUT / "comparacion_50_100.csv", index=False)

    trans = (paired.groupby(["rate", "pf", "estado_50k", "estado_100k"])
             .size().rename("n").reset_index())
    trans.to_csv(OUT / "transiciones_50_100.csv", index=False)

    # Movimiento: |Δ| 0-50k vs 50-100k y dispersión intra-ventana 80-100k.
    b0 = b[b["step"] == 0].set_index("run_key")["pir"]
    paired2 = paired.set_index("run_key").copy()
    paired2["pir_0"] = b0
    paired2["abs_0_50"] = (paired2["pir_50k"] - paired2["pir_0"]).abs()
    intrasd = (b[b["step"] >= 80000].groupby("run_key")["pir"].std()
               .rename("sd_80_100"))
    paired2 = paired2.join(intrasd)
    mov = (paired2.groupby(["rate", "pf"])
           .agg(n=("pir_50k", "size"),
                abs_0_50=("abs_0_50", "mean"),
                abs_50_100=("abs_delta", "mean"),
                frac_move_005=("abs_delta", lambda s: (s > 0.05).mean()),
                sd_80_100=("sd_80_100", "median"))
           .reset_index())
    mov.to_csv(OUT / "movimiento_50_100.csv", index=False)
    return comp, trans, mov, paired


# -----------------------------------------------------------------------------
# Figuras
# -----------------------------------------------------------------------------
def save(fig, name: str):
    fig.savefig(OUT / name, dpi=250, bbox_inches="tight")
    plt.close(fig)
    print("figura ->", name)


def fig_phase(phase: pd.DataFrame):
    fig, axes = plt.subplots(1, 2, figsize=(13.5, 5.6), sharey=True)
    for ax, pf in zip(axes, [1, 5]):
        for strat in ["random", "income-level", "strategic"]:
            d = phase[(phase["horizonte"] == "50k") & (phase["estrategia"] == strat)
                      & (phase["pf"] == pf) & (phase["metrica"] == "final")
                      & (phase["fuente"].isin(["strategic_50k_N30", "random_50k_final_N30",
                                               "income_50k_final_N15"]))]
            d = d.sort_values("rate")
            if d.empty:
                continue
            ax.errorbar(d["rate"], d["media"],
                        yerr=[d["media"] - d["ic95_low"], d["ic95_high"] - d["media"]],
                        fmt="o-", color=COLORS[strat], lw=2.2, ms=6, capsize=3,
                        ls="--" if pf == 5 else "-", label=LABELS[strat])
        ax.axhline(THRESH_COLAPSO, color="crimson", ls=":", lw=1.2)
        ax.axhline(UMBRAL_TECHO, color="gray", ls=":", lw=1.2)
        ax.set_title(f"PF = {pf}  ({'memoria corta' if pf == 1 else 'memoria larga'})")
        ax.set_xlabel("Tasa de auditoría (audit-rate)")
        ax.set_xlim(0.003, 0.042)
        ax.set_ylim(0, 1.04)
        ax.grid(alpha=0.25)
    axes[0].set_ylabel("PIR final (tick 50.000)")
    axes[0].text(0.0035, 0.16, "umbral colapso 0,15", color="crimson", fontsize=8)
    axes[0].text(0.0035, 0.91, "techo 0,90", color="gray", fontsize=8)
    axes[1].legend(title="Estrategia", loc="lower right", frameon=True)
    fig.suptitle("Curva de fase a 50.000 ticks: PIR final vs cobertura\n"
                 "media ± IC95% (N=30 estratégica/aleatoria; N=15 nivel de ingreso)",
                 fontsize=13, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.90])
    save(fig, "fig1_curva_fase.png")


def fig_window(phase: pd.DataFrame):
    d = phase[(phase["horizonte"] == "50k") & (phase["metrica"].isin(["final", "ventana"]))]
    d = d[d["fuente"].isin(["strategic_50k_N30", "control_random_N5", "control_income-level_N5"])]
    fig, axes = plt.subplots(1, 2, figsize=(14, 5.6))
    ax = axes[0]
    for strat in ["strategic", "random", "income-level"]:
        for pf in [1, 5]:
            a = d[(d["estrategia"] == strat) & (d["pf"] == pf) & (d["metrica"] == "final")]
            b = d[(d["estrategia"] == strat) & (d["pf"] == pf) & (d["metrica"] == "ventana")]
            if a.empty or b.empty:
                continue
            m = a.merge(b, on=["estrategia", "pf", "rate"], suffixes=("_f", "_w"))
            ax.scatter(m["media_f"], m["media_w"], s=45, color=COLORS[strat],
                       marker="o" if pf == 1 else "^",
                       facecolor=COLORS[strat] if pf == 1 else "none",
                       alpha=0.9, label=f"{LABELS[strat]} PF{pf}")
    ax.plot([0, 1], [0, 1], color="black", lw=1, ls="--")
    ax.set_xlim(0, 1.02)
    ax.set_ylim(0, 1.02)
    ax.set_xlabel("PIR final (tick 50.000)")
    ax.set_ylabel("PIR medio ventana 30.000–50.000")
    ax.set_title("(a) Ventana vs valor final por celda")
    ax.grid(alpha=0.25)
    ax.legend(fontsize=7, ncol=2, loc="upper left")

    ax = axes[1]
    for strat in ["strategic", "random", "income-level"]:
        for pf in [1, 5]:
            a = d[(d["estrategia"] == strat) & (d["pf"] == pf) & (d["metrica"] == "final")]
            b = d[(d["estrategia"] == strat) & (d["pf"] == pf) & (d["metrica"] == "ventana")]
            if a.empty or b.empty:
                continue
            m = a.merge(b, on=["estrategia", "pf", "rate"], suffixes=("_f", "_w"))
            ax.plot(m["rate"], m["media_w"] - m["media_f"], "o-",
                    color=COLORS[strat], lw=1.8, ms=5,
                    ls="--" if pf == 5 else "-", alpha=0.9,
                    label=f"{LABELS[strat]} PF{pf}")
    ax.axhline(0, color="black", lw=1)
    ax.set_xlabel("Tasa de auditoría")
    ax.set_ylabel("PIR ventana − PIR final")
    ax.set_title("(b) Sesgo del snapshot final en celdas transicionales")
    ax.grid(alpha=0.25)
    fig.suptitle("Valor final vs media de la ventana 30k–50k\n"
                 "estratégica N=30; controles per-step N=5 (aleatoria y nivel de ingreso)",
                 fontsize=13, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.90])
    save(fig, "fig2_ventana_vs_final.png")


def fig_trajectories(data: dict[str, pd.DataFrame]):
    s = data["strategic_50k"]
    rates = sorted(s["rate"].unique())
    colors = plt.cm.viridis(np.linspace(0, 0.95, len(rates)))
    fig, axes = plt.subplots(1, 2, figsize=(14, 6), sharey=True)
    for ax, pf in zip(axes, [1, 5]):
        for rate, color in zip(rates, colors):
            g = s[(s["rate"] == rate) & (s["pf"] == pf)]
            # 6 runs por celda, submuestreados cada 500 ticks
            keys = g["run_key"].drop_duplicates().sort_values().iloc[::max(1, 30 // 6)][:6]
            for k in keys:
                gg = g[g["run_key"] == k]
                ax.plot(gg["step"], gg["pir"], color=color, alpha=0.20, lw=0.8)
            q = g.groupby("step")["pir"].quantile([0.5, 0.25, 0.75]).unstack()
            ax.plot(q.index, q[0.5], color=color, lw=2.4,
                    ls="--" if pf == 5 else "-", label=f"{rate:.3f}")
            ax.fill_between(q.index, q[0.25], q[0.75], color=color, alpha=0.07)
        ax.axvline(30000, color="gray", ls=":", lw=1)
        ax.axhline(THRESH_COLAPSO, color="crimson", ls=":", lw=1)
        ax.set_xlabel("Tick")
        ax.set_xticks(np.arange(0, 50001, 10000))
        ax.set_xticklabels([f"{int(x):,}".replace(",", ".")
                            for x in np.arange(0, 50001, 10000)])
        ax.set_ylim(0, 1.03)
        ax.set_title(f"PF = {pf}")
        ax.grid(alpha=0.22)
    axes[0].set_ylabel("PIR (media de contribuyentes)")
    axes[1].legend(title="audit-rate", fontsize=7, title_fontsize=8,
                   loc="center left", bbox_to_anchor=(1.01, 0.5))
    fig.suptitle("Trayectorias estratégicas (50k): mediana e IQR por tasa\n"
                 "líneas finas: 6 runs por celda; línea vertical: inicio ventana 30k",
                 fontsize=13, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.90])
    save(fig, "fig3_trayectorias.png")


def fig_distributions(phase: pd.DataFrame, data: dict[str, pd.DataFrame],
                      anova_resid=None, anova_fitted=None):
    s = data["strategic_50k"]
    s = s[s["step"] == 50000]
    r = data["random_50k"]
    i = data["income_50k"]
    rates = sorted(s["rate"].unique())
    fig, axes = plt.subplots(2, 2, figsize=(15, 10),
                             gridspec_kw={"height_ratios": [1.35, 1]})
    for ax, pf in zip(axes[0], [1, 5]):
        positions = np.arange(len(rates))
        vals = [s[(s["rate"] == rate) & (s["pf"] == pf)]["pir"].values for rate in rates]
        parts = ax.violinplot(vals, positions=positions, widths=0.65,
                              showmeans=False, showmedians=True, showextrema=False)
        for pc in parts["bodies"]:
            pc.set_facecolor(COLORS["strategic"])
            pc.set_alpha(0.35)
        parts["cmedians"].set_color(COLORS["strategic"])
        parts["cmedians"].set_linewidth(2)
        for j, rate in enumerate(rates):
            rr = r[(r["rate"] == rate) & (r["pf"] == pf)]["pir"]
            ii = i[(i["rate"] == rate) & (i["pf"] == pf)]["pir"]
            ax.scatter(np.full(len(rr), j - 0.18), rr, color=COLORS["random"],
                       s=12, alpha=0.65, zorder=3)
            ax.scatter(np.full(len(ii), j + 0.18), ii, color=COLORS["income-level"],
                       s=12, alpha=0.65, zorder=3)
            ax.scatter(j, rr.mean(), color=COLORS["random"], marker="_", s=220,
                       linewidths=2.2, zorder=4)
            ax.scatter(j, ii.mean(), color=COLORS["income-level"], marker="_", s=220,
                       linewidths=2.2, zorder=4)
        ax.axhline(THRESH_COLAPSO, color="crimson", ls=":", lw=1.1)
        ax.axhline(UMBRAL_TECHO, color="gray", ls=":", lw=1.1)
        ax.set_xticks(positions)
        ax.set_xticklabels([f"{x:.3f}" for x in rates], rotation=45, ha="right")
        ax.set_xlabel("Tasa de auditoría")
        ax.set_ylabel("PIR final")
        ax.set_ylim(0, 1.03)
        ax.set_title(f"PF = {pf}: distribución por run")
        ax.grid(alpha=0.2, axis="y")
    handles = [Patch(facecolor=COLORS["strategic"], alpha=0.35, label="Estratégica (violín)"),
               Line2D([0], [0], marker="o", color="w", markerfacecolor=COLORS["random"],
                      markersize=6, label="Aleatoria (puntos, media _)"),
               Line2D([0], [0], marker="o", color="w", markerfacecolor=COLORS["income-level"],
                      markersize=6, label="Nivel de ingreso (puntos, media _)")]
    fig.legend(handles=handles, loc="upper center", ncol=3, frameon=False,
               bbox_to_anchor=(0.5, 0.945), fontsize=9)

    # Diagnóstico ANOVA 50k
    ax = axes[1, 0]
    if anova_resid is not None:
        stats.probplot(anova_resid, dist="norm", plot=ax)
        ax.get_lines()[0].set_markerfacecolor(COLORS["strategic"])
        ax.get_lines()[0].set_markeredgecolor(COLORS["strategic"])
        ax.get_lines()[0].set_markersize(3)
        ax.get_lines()[1].set_color("black")
        ax.set_title("(c) QQ de residuos ANOVA 50k (colas pesadas)")
        ax.set_xlabel("Cuantiles teóricos normales")
        ax.set_ylabel("Residuos")
    ax = axes[1, 1]
    if anova_resid is not None:
        ax.scatter(anova_fitted, anova_resid, s=12, alpha=0.45,
                   color=COLORS["strategic"])
        ax.axhline(0, color="black", lw=1)
        ax.set_title("(d) Residuos vs ajuste: heterocedasticidad")
        ax.set_xlabel("PIR ajustado (media de celda)")
        ax.set_ylabel("Residuo")
        ax.text(0.02, 0.96, "SD máx/mín = 128\nLevene p < 1e-39",
                transform=ax.transAxes, va="top", fontsize=8,
                bbox=dict(boxstyle="round", fc="white", alpha=0.8, ec="gray"))
        ax.grid(alpha=0.2)
    fig.suptitle("Distribución por run y diagnóstico del ANOVA de dos vías (estratégica, 50k)",
                 fontsize=13, fontweight="bold", y=0.985)
    fig.tight_layout(rect=[0, 0, 1, 0.90])
    save(fig, "fig4_distribuciones_anova.png")


def fig_collapse(collapse_summary: pd.DataFrame, collapse_runs: pd.DataFrame):
    fig = plt.figure(figsize=(16, 5.2))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.25, 1.25, 0.9])
    # (a) heatmap fracción
    ax = fig.add_subplot(gs[0, 0])
    rates = sorted(collapse_summary["rate"].unique())
    mat = []
    labels = []
    for horizon in ["50k", "100k"]:
        for pf in [1, 5]:
            row = []
            for rate in rates:
                q = collapse_summary[(collapse_summary["horizonte"] == horizon)
                                     & (collapse_summary["pf"] == pf)
                                     & (collapse_summary["rate"] == rate)]
                row.append(q["frac_colapso"].iloc[0] if len(q) else np.nan)
            mat.append(row)
            labels.append(f"{horizon} PF{pf}")
    cmap_c = plt.cm.Reds.copy()
    cmap_c.set_bad("#d9d9d9")
    im = ax.imshow(np.ma.masked_invalid(np.array(mat)), aspect="auto",
                   cmap=cmap_c, vmin=0, vmax=1)
    ax.set_xticks(range(len(rates)))
    ax.set_xticklabels([f"{x:.3f}" for x in rates], rotation=45, ha="right")
    ax.set_yticks(range(len(labels)))
    ax.set_yticklabels(labels, fontsize=8)
    for a in range(len(labels)):
        for b in range(len(rates)):
            v = mat[a][b]
            if np.isnan(v):
                ax.text(b, a, "n/a", ha="center", va="center", fontsize=6, color="gray")
            else:
                ax.text(b, a, f"{v:.2f}", ha="center", va="center",
                        fontsize=7, color="white" if v > 0.5 else "black")
    ax.set_title("(a) Fracción de runs con PIR<0,15\nsostenido 2.000 ticks")
    ax.set_xlabel("Tasa de auditoría")
    ax.text(0.99, -0.28, "n/a: 100k no corrió tasas >0,025", transform=ax.transAxes,
            ha="right", va="top", fontsize=7, color="gray")
    fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)

    # (b) KM
    ax = fig.add_subplot(gs[0, 1])
    for horizon in ["50k", "100k"]:
        g = collapse_runs[(collapse_runs["horizonte"] == horizon)
                          & (collapse_runs["rate"] == 0.005) & (collapse_runs["pf"] == 1)]
        times = g["t_colapso"].fillna(g["t_censura"]).values
        events = g["evento"].values
        event_times = np.sort(np.unique(times[events == 1]))
        S, xs, ys = 1.0, [0], [1.0]
        for t in event_times:
            at_risk = int(np.sum(times >= t))
            d = int(np.sum((times == t) & (events == 1)))
            S *= (1 - d / at_risk)
            xs.append(t); ys.append(S)
        xs.append(50000 if horizon == "50k" else 100000); ys.append(S)
        ax.step(xs, ys, where="post", lw=2.2,
                label=f"{horizon} (eventos={events.sum()}/30)")
    ax.axhline(0.5, color="gray", ls=":", lw=1)
    ax.set_xlabel("Tick")
    ax.set_ylabel("Fracción aún no colapsada (KM)")
    ax.set_ylim(0, 1.03)
    ax.set_xlim(0, 100000)
    ax.set_xticks(np.arange(0, 100001, 10000))
    ax.set_xticklabels([f"{int(x):,}".replace(",", ".") for x in np.arange(0, 100001, 10000)],
                       rotation=45, ha="right")
    ax.set_title("(b) Supervivencia, estratégica PF1 rate=0,005")
    ax.legend(fontsize=8)
    ax.grid(alpha=0.2)

    # (c) tiempos
    ax = fig.add_subplot(gs[0, 2])
    plot_data = []
    for horizon in ["50k", "100k"]:
        g = collapse_runs[(collapse_runs["horizonte"] == horizon) & (collapse_runs["evento"] == 1)]
        for _, r in g.iterrows():
            plot_data.append((horizon, r["t_colapso"]))
    if plot_data:
        dd = pd.DataFrame(plot_data, columns=["horizonte", "t"])
        sns.stripplot(data=dd, x="horizonte", y="t", ax=ax, size=4,
                      color=COLORS["strategic"], alpha=0.7, jitter=0.18)
        sns.boxplot(data=dd, x="horizonte", y="t", ax=ax, width=0.35,
                    color=COLORS["strategic"], showfliers=False,
                    boxprops=dict(alpha=0.25))
    ax.set_xlabel("Horizonte")
    ax.set_ylabel("Tick de colapso")
    ax.set_title("(c) Tiempos de colapso\n(solo PF1 rate=0,005)")
    ax.grid(alpha=0.2, axis="y")
    fig.suptitle("Colapso: definición pre-registrada PIR<0,15 sostenido 2.000 ticks",
                 fontsize=13, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.92])
    save(fig, "fig5_colapso.png")


def fig_gmm(bimod: pd.DataFrame, data: dict[str, pd.DataFrame]):
    cells = [
        ("50k", 0.015, 1), ("50k", 0.015, 5), ("50k", 0.020, 5), ("50k", 0.025, 5),
        ("100k", 0.010, 1), ("100k", 0.015, 1), ("100k", 0.015, 5), ("100k", 0.020, 5),
    ]
    fig, axes = plt.subplots(2, 4, figsize=(18, 8.5))
    for ax, (horizon, rate, pf) in zip(axes.ravel(), cells):
        key = "strategic_50k" if horizon == "50k" else "conflictivos_100k"
        final = 50000 if horizon == "50k" else 100000
        x = np.sort(data[key].loc[(data[key]["step"] == final)
                                  & (data[key]["rate"] == rate)
                                  & (data[key]["pf"] == pf), "pir"].values)
        row = bimod[(bimod["horizonte"] == horizon) & (bimod["rate"] == rate)
                    & (bimod["pf"] == pf)].iloc[0]
        n = len(x)
        ax.step(x, np.arange(1, n + 1) / n, where="post", color=COLORS["strategic"],
                lw=2.2, label="ECDF")
        X = x.reshape(-1, 1)
        gm1 = GaussianMixture(1, covariance_type="full", n_init=10,
                              random_state=0).fit(X)
        gm2 = GaussianMixture(2, covariance_type="full", n_init=50,
                              random_state=0).fit(X)
        grid = np.linspace(0, 1, 500)
        def cdf(gm):
            out = np.zeros_like(grid)
            for w, mu, var in zip(gm.weights_, gm.means_.ravel(), gm.covariances_.ravel()):
                out += w * stats.norm.cdf(grid, mu, np.sqrt(var))
            return out
        ax.plot(grid, cdf(gm1), color="black", lw=1.4, ls=":", label="GMM 1")
        ax.plot(grid, cdf(gm2), color="#555555", lw=1.6, ls="--", label="GMM 2")
        for mu, w in zip(gm2.means_.ravel(), gm2.weights_):
            if w >= 0.05:
                ax.axvline(mu, color="#555555", lw=0.8, ls="--", alpha=0.7)
        ax.axvline(0.15, color="crimson", ls=":", lw=1)
        ax.set_title(f"{horizon} · PF{pf} · rate={rate:.3f}", fontsize=10)
        ax.set_xlim(0, 1.02)
        ax.set_ylim(-0.02, 1.04)
        ax.set_xlabel("PIR final")
        ax.set_ylabel("Frecuencia acumulada")
        flag = " [TECHO]" if row["flag_techo"] else (
            " [OUTLIER]" if row["flag_outlier"] else "")
        ax.text(0.02, 0.97,
                f"dip p={row['dip_p']:.3f}\nΔBIC={row['delta_bic']:.0f}\n"
                f"μ={row['mu_low']:.2f}/{row['mu_high']:.2f}\n"
                f"w={row['w_low']:.2f}/{row['w_high']:.2f}{flag}",
                transform=ax.transAxes, va="top", fontsize=7,
                bbox=dict(boxstyle="round", fc="white", alpha=0.85, ec="gray"))
        ax.grid(alpha=0.15)
    fig.suptitle("Distribuciones acumuladas y mezclas GMM en celdas críticas (estratégica)\n"
                 "ΔBIC>10 favorece 2 componentes; [OUTLIER] = componente minoritaria <10%",
                 fontsize=13, fontweight="bold", y=0.985)
    handles = [Line2D([0], [0], color=COLORS["strategic"], lw=2.2, label="ECDF observada"),
               Line2D([0], [0], color="black", lw=1.4, ls=":", label="GMM 1 componente"),
               Line2D([0], [0], color="#555555", lw=1.6, ls="--", label="GMM 2 componentes")]
    fig.legend(handles=handles, loc="upper center", ncol=3, frameon=False,
               bbox_to_anchor=(0.5, 0.935), fontsize=9)
    fig.tight_layout(rect=[0, 0, 1, 0.89])
    save(fig, "fig6_gmm_criticas.png")


def fig_50_vs_100(comp, paired, mov, data):
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    # (a) paired scatter
    ax = axes[0, 0]
    rates = sorted(paired["rate"].unique())
    colors = plt.cm.viridis(np.linspace(0, 0.95, len(rates)))
    for rate, color in zip(rates, colors):
        for pf, marker in [(1, "o"), (5, "^")]:
            g = paired[(paired["rate"] == rate) & (paired["pf"] == pf)]
            ax.scatter(g["pir_50k"], g["pir_100k"], s=28, color=color, marker=marker,
                       alpha=0.75, edgecolor="white", linewidth=0.3)
    ax.plot([0, 1], [0, 1], color="black", ls="--", lw=1)
    ax.set_xlim(0, 1.02)
    ax.set_ylim(0, 1.02)
    ax.set_xlabel("PIR a 50.000 (misma corrida)")
    ax.set_ylabel("PIR a 100.000")
    ax.set_title("(a) Trayectoria 50k→100k (corridas 100k, N=30/celda)")
    ax.grid(alpha=0.2)
    sm = plt.cm.ScalarMappable(norm=plt.Normalize(min(rates), max(rates)),
                               cmap=plt.cm.viridis)
    cb = fig.colorbar(sm, ax=ax, fraction=0.046, pad=0.02)
    cb.set_label("audit-rate", fontsize=8)
    handles = [Line2D([0], [0], marker="o", color="w", markerfacecolor="gray", label="PF1"),
               Line2D([0], [0], marker="^", color="w", markerfacecolor="gray", label="PF5")]
    ax.legend(handles=handles, fontsize=8, loc="lower right")

    # (b) delta by cell
    ax = axes[0, 1]
    xpos, labels = [], []
    pos = 0
    for rate in rates:
        for pf in [1, 5]:
            g = paired[(paired["rate"] == rate) & (paired["pf"] == pf)]["delta"]
            ax.scatter(np.full(len(g), pos), g, s=12, alpha=0.55,
                       color=COLORS["strategic"], marker="o" if pf == 1 else "^")
            ax.plot([pos - 0.22, pos + 0.22], [g.mean(), g.mean()], color="black", lw=1.5)
            xpos.append(pos); labels.append(f"{rate:.3f}\nPF{pf}")
            pos += 1
    ax.axhline(0, color="black", lw=1)
    ax.set_xticks(xpos)
    ax.set_xticklabels(labels, fontsize=6, rotation=90)
    ax.set_ylabel("PIR(100k) − PIR(50k)")
    ax.set_title("(b) Cambio en la segunda mitad")
    ax.grid(alpha=0.2, axis="y")

    # (c) fraction ceiling
    ax = axes[1, 0]
    width = 0.38
    for j, (col, lab, color) in enumerate([("frac_techo50", "50k", "#8c8c8c"),
                                            ("frac_techo100", "100k", COLORS["strategic"])]):
        vals = []
        for rate in rates:
            for pf in [1, 5]:
                q = comp[(comp["rate"] == rate) & (comp["pf"] == pf)]
                vals.append(q[col].iloc[0] if len(q) else np.nan)
        ax.bar(np.arange(len(vals)) + (j - 0.5) * width, vals, width, label=lab, color=color)
    ax.set_xticks(np.arange(len(vals)))
    ax.set_xticklabels(labels, fontsize=6, rotation=90)
    ax.set_ylabel("Fracción con PIR>0,90")
    ax.set_ylim(0, 1.05)
    ax.set_title("(c) Fracción en techo")
    ax.legend(fontsize=8)
    ax.grid(alpha=0.2, axis="y")

    # (d) movement
    ax = axes[1, 1]
    w = 0.35
    xx = np.arange(len(mov))
    ax.bar(xx - w / 2, mov["abs_0_50"], w, label="|Δ| 0–50k", color="#bdbdbd")
    ax.bar(xx + w / 2, mov["abs_50_100"], w, label="|Δ| 50–100k", color=COLORS["strategic"])
    ax.set_xticks(xx)
    ax.set_xticklabels([f"{r:.3f}\nPF{p}" for r, p in zip(mov["rate"], mov["pf"])],
                       fontsize=6, rotation=90)
    ax.set_ylabel("Cambio absoluto medio de PIR")
    ax.set_title("(d) Los runs siguen moviéndose (100k)")
    ax.legend(fontsize=8)
    ax.grid(alpha=0.2, axis="y")
    fig.suptitle("50.000 vs 100.000 ticks: persistencia, techo y movimiento",
                 fontsize=13, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    save(fig, "fig7_50k_vs_100k.png")


def fig_correlations(corr, data):
    rl = run_level(data["strategic_50k"], 50000, snap_step=10000)
    fig, axes = plt.subplots(2, 3, figsize=(18, 10))
    specs = [
        ("signal", "Cobertura de señales (fracción alguna vez detectada)", axes[0, 0]),
        ("pra", "PRA final (aversión al riesgo media)", axes[0, 1]),
        ("detection_rate", "Detección por 1.000 contribuyente-ticks", axes[0, 2]),
        ("pir_10k", "PIR a 10.000 ticks", axes[1, 0]),
    ]
    for var, xlabel, ax in specs:
        for pf, marker in [(1, "o"), (5, "^")]:
            g = rl[rl["pf"] == pf]
            ax.scatter(g[var], g["pir"], s=22, color=COLORS["strategic"], marker=marker,
                       alpha=0.55, edgecolor="white", linewidth=0.3)
        rs, ps = stats.spearmanr(rl[var], rl["pir"])
        ax.set_xlabel(xlabel)
        ax.set_ylabel("PIR final (50k)")
        ax.set_title(f"ρ Spearman global={rs:+.2f} (p={ps:.1e})")
        ax.grid(alpha=0.2)
    handles = [Line2D([0], [0], marker="o", color="w", markerfacecolor=COLORS["strategic"],
                      label="PF1"), Line2D([0], [0], marker="^", color="w",
                      markerfacecolor=COLORS["strategic"], label="PF5")]
    axes[0, 0].legend(handles=handles, fontsize=8)

    # (e) summary heatmap
    ax = axes[1, 1]
    vars_ = ["signal", "pra", "detection_rate", "pir_10k"]
    names = ["señales", "PRA", "detección", "PIR(10k)"]
    glob, part, pf1, pf5 = [], [], [], []
    for v in vars_:
        g = corr[(corr["horizonte"] == "50k") & (corr["variable"] == v)]
        glob.append(g[g["ambito"] == "global"]["spearman_rho"].iloc[0])
        part.append(g[g["ambito"] == "parcial_rate"]["spearman_rho"].iloc[0])
        pf1.append(g[g["ambito"] == "pf"].set_index("subgrupo").loc["PF1", "spearman_rho"])
        pf5.append(g[g["ambito"] == "pf"].set_index("subgrupo").loc["PF5", "spearman_rho"])
    mat = np.array([glob, part, pf1, pf5])
    im = ax.imshow(mat, cmap="RdBu_r", vmin=-1, vmax=1, aspect="auto")
    ax.set_xticks(np.arange(len(names)))
    ax.set_xticklabels(names, fontsize=8)
    ax.set_yticks(np.arange(4))
    ax.set_yticklabels(["global", "parcial rate", "PF1", "PF5"], fontsize=8)
    for i in range(4):
        for j in range(len(names)):
            ax.text(j, i, f"{mat[i, j]:+.2f}", ha="center", va="center",
                    fontsize=8, color="white" if abs(mat[i, j]) > 0.55 else "black")
    ax.set_title("(e) La correlación global esconde confusión por PF/tasa")
    fig.colorbar(im, ax=ax, fraction=0.046, pad=0.03, label="ρ Spearman")

    # (f) by-rate correlations
    ax = axes[1, 2]
    rates = sorted(rl["rate"].unique())
    for v, lab, color in [("signal", "señales", "#2ca02c"),
                           ("pra", "PRA", "#9467bd"),
                           ("detection_rate", "detección", "#d62728")]:
        vals = []
        for rate in rates:
            g = rl[rl["rate"] == rate]
            vals.append(stats.spearmanr(g[v], g["pir"])[0])
        ax.plot(rates, vals, "o-", label=lab, color=color, lw=1.8)
    ax.axhline(0, color="black", lw=1)
    ax.set_xlabel("Tasa de auditoría")
    ax.set_ylabel("ρ Spearman intra-tasa")
    ax.set_title("(f) Correlación dentro de cada tasa")
    ax.legend(fontsize=8)
    ax.grid(alpha=0.2)
    fig.suptitle("Correlaciones con PIR final (estratégica, 50k): global vs intra-tasa",
                 fontsize=13, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    save(fig, "fig8_correlaciones.png")


# -----------------------------------------------------------------------------
# Main
# -----------------------------------------------------------------------------
def main():
    OUT.mkdir(parents=True, exist_ok=True)
    print("Leyendo datos...")
    data = load_all()
    print("Validando integridad...")
    integ = check_integrity(data)
    print(f"Integridad: {len(integ)} chequeos, fallos={int((~integ['ok']).sum())}; "
          f"detalle en integridad.csv")

    print("Curva de fase...")
    phase, runlevels = build_phase(data)
    print("Colapso...")
    collapse_runs, collapse_summary = build_collapse(data)
    print("Bimodalidad...")
    bimod = build_bimodality(data)
    print("Contrastes...")
    contrasts = build_contrasts(data)
    print("ANOVA...")
    anova, anova_diag, anova_robust = build_anova(data)
    print("Correlaciones...")
    corr = build_correlations(data)
    print("50k vs 100k...")
    comp, trans, mov, paired = build_50_vs_100(data, bimod)

    # Resumen compacto de hallazgos para el informe.
    key = {
        "integrity_failures": int((~integ["ok"]).sum()),
        "n_runs": {k: int(v["run_key"].nunique()) for k, v in data.items()},
        "phase_rows": int(len(phase)),
        "collapse_cells": collapse_summary.loc[collapse_summary["eventos"] > 0,
                                               ["horizonte", "rate", "pf", "eventos", "n"]]
                              .to_dict(orient="records"),
        "bimod_consistent": bimod.loc[bimod["interpretacion"].str.startswith("bimodalidad"),
                                      ["horizonte", "rate", "pf", "dip_p", "dip_p_holm",
                                       "delta_bic", "mu_low", "mu_high", "w_low"]]
                                 .to_dict(orient="records"),
        "anova": anova.to_dict(orient="records"),
        "anova_robustez": anova_robust.to_dict(orient="records"),
    }
    (OUT / "hallazgos_clave.json").write_text(
        json.dumps(key, indent=2, ensure_ascii=False), encoding="utf-8")

    print("Figuras...")
    fig_phase(phase)
    fig_window(phase)
    fig_trajectories(data)
    # Residuos ANOVA 50k para el panel de diagnóstico.
    s50 = data["strategic_50k"]
    s50 = s50[s50["step"] == 50000]
    _, _, resid, fitted = two_way_anova(s50)
    fig_distributions(phase, data, resid, fitted)
    fig_collapse(collapse_summary, collapse_runs)
    fig_gmm(bimod, data)
    fig_50_vs_100(comp, paired, mov, data)
    fig_correlations(corr, data)

    print("\nListo. Archivos en", OUT)
    print("\nResumen de colapso:")
    print(collapse_summary.loc[collapse_summary["eventos"] > 0].to_string(index=False))
    print("\nBimodalidad consistente:")
    print(bimod.loc[bimod["interpretacion"].str.startswith("bimodalidad"),
                    ["horizonte", "rate", "pf", "dip_p", "dip_p_holm", "delta_bic",
                     "mu_low", "mu_high", "w_low", "w_high"]].to_string(index=False))
    print("\nContrastes (primeras filas):")
    print(contrasts.head(10).to_string(index=False))


if __name__ == "__main__":
    main()
