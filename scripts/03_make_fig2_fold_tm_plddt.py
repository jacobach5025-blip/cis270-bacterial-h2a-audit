#!/usr/bin/env python3
# 업데이트: 2026-12-27 15:58 KST
"""03_make_fig2_fold_tm_plddt.py — Figure 2.

Fold comparison of the template-free AF3 models against the template-based AFDB v6
region (549-654) and PDB 1KX5 histone chains (auth_asym_id: C/G = H2A, D/H = H2B,
A/E = H3, B/F = H4).

Panels:
  A  MONO model vs 1KX5 H2A_C / H2B_D / H3_A / H4_B (query-normalised TM) + AFDB 0.811 line
  B  Template-based AFDB v6 TM 0.811 vs template-free AF3 MONO TM 0.737-0.777 (drop -0.074 at m0)
  C  COMPLEX: chain A vs 1KX5 C, chain B vs 1KX5 D, concatenated AB vs C+D (query / target)
  D  all-atom pLDDT, MONO vs COMPLEX chain A per model (paired)
  E  Calpha pLDDT, MONO vs COMPLEX chain A per model (paired)
  F  MONO TM against all eight 1KX5 histone chains, grouped by histone class

Reads results/af3_15model_table.json and results/af3_summary.json.
Writes figures/fig2_fold_comparison_tm_and_plddt.png (300 dpi) and .pdf.
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "results")
FIG = os.path.join(PKG, "figures")
os.makedirs(FIG, exist_ok=True)

T = json.load(open(os.path.join(RES, "af3_15model_table.json"), encoding="utf-8"))
mono = T["monomer"]["models"]
cx = T["complex"]["models"]
dec = T["decoy"]["models"]

C_MONO = "#1B7837"
C_A = "#4C78A8"
C_B = "#8C5FB0"
C_S = "#E08214"
C_REF = "#B05A3C"
GREY = "#666666"
AFDB_TM = 0.811


def scatter_group(ax, x, vals, color, marker="o", jitter=0.13, rng=None):
    vals = np.asarray(vals, dtype=float)
    rng = rng or np.random.default_rng(11)
    xx = x + rng.uniform(-jitter, jitter, len(vals))
    ax.scatter(xx, vals, s=34, color=color, marker=marker, edgecolors="white", linewidths=0.7, zorder=3)
    ax.plot([x - 0.24, x + 0.24], [vals.mean()] * 2, color=color, lw=1.9, zorder=2)
    return vals


def style(ax, title, ylabel, ylim):
    ax.set_title(title, loc="left", fontweight="bold", fontsize=9.1)
    ax.set_ylabel(ylabel, fontsize=8.0)
    ax.set_ylim(*ylim)
    ax.grid(axis="y", alpha=0.16)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def label_x(ax, texts, fs=6.7):
    ax.set_xticks(range(len(texts)))
    ax.set_xticklabels(texts, fontsize=fs)


fig, axes = plt.subplots(2, 3, figsize=(13.0, 8.6))
rng = np.random.default_rng(275)

# ---------------- A  MONO vs 1KX5 histone chains
ax = axes[0, 0]
groups = [("H2A_C", "C"), ("H2B_D", "D"), ("H3_A", "A"), ("H4_B", "B")]
cols = [C_MONO, C_A, C_B, C_S]
vals = {}
for i, (k, _) in enumerate(groups):
    v = scatter_group(ax, i, [m["tm"][k]["tm_norm_query"] for m in mono], cols[i], rng=rng)
    vals[k] = v
    ax.text(i, 0.792, f"{v.min():.3f}–{v.max():.3f}", ha="center", fontsize=6.1, color="#333333")
ax.axhline(AFDB_TM, color=C_REF, ls="--", lw=1.1)
ax.text(3.45, AFDB_TM + 0.006, "AFDB v6 (template-based) 0.811", fontsize=6.1, color=C_REF, ha="right")
ax.set_ylim(0.50, 0.86)
label_x(ax, ["1KX5 C\nH2A", "1KX5 D\nH2B", "1KX5 A\nH3", "1KX5 B\nH4"])
style(ax, "A  MONO model TM vs 1KX5 histone chains (query norm.)", "TM-score", (0.50, 0.86))
ax.text(0.02, 0.035, "H2A C is top in 5/5 models; gap over next (H2B D) +0.089 to +0.161",
        transform=ax.transAxes, fontsize=6.2, color="#333333")

# ---------------- B  AFDB vs AF3 template-free contrast
ax = axes[0, 1]
ax.axhspan(AFDB_TM, AFDB_TM, color=C_REF)
ax.axhline(AFDB_TM, color=C_REF, ls="--", lw=1.2)
ax.scatter([0], [AFDB_TM], s=70, color=C_REF, marker="D", zorder=4)
ax.text(0.08, AFDB_TM + 0.012, "AFDB v6 model (4 H2A templates)", fontsize=6.3, color=C_REF)
v = scatter_group(ax, 1, [m["tm"]["H2A_C"]["tm_norm_query"] for m in mono], C_MONO, rng=rng)
ax.text(1.08, v.max() + 0.012, f"AF3 template-free\n{v.min():.3f}–{v.max():.3f}", fontsize=6.1, color="#333333")
deltas = [round(m["tm"]["H2A_C"]["tm_norm_query"] - AFDB_TM, 3) for m in mono]
ax.text(1.0, 0.722, f"Δ (m0) {deltas[0]:+.3f}\nΔ range {min(deltas):+.3f} to {max(deltas):+.3f}",
        ha="center", fontsize=6.1, color=C_REF)
label_x(ax, ["AFDB v6\n549–654\n(template-based)", "AF3 MONO\n549–654\n(template-free)"])
style(ax, "B  Template removal lowers H2A TM 0.03–0.07", "TM-score vs 1KX5 C", (0.70, 0.86))
ax.text(0.02, 0.035, "but H2A fold persists without any H2A template supplied",
        transform=ax.transAxes, fontsize=6.2, color="#333333")

# ---------------- C  COMPLEX TM
ax = axes[0, 2]
vA = scatter_group(ax, 0, [m["tm"]["chainA_vs_1KX5_C"]["tm_norm_query"] for m in cx], C_A, rng=rng)
vB = scatter_group(ax, 1, [m["tm"]["chainB_vs_1KX5_D"]["tm_norm_query"] for m in cx], C_B, rng=rng)
vQ = scatter_group(ax, 2, [m["tm"]["AB_vs_1KX5_CD"]["tm_norm_query"] for m in cx], C_S, "s", rng=rng)
vT = scatter_group(ax, 3, [m["tm"]["AB_vs_1KX5_CD"]["tm_norm_target"] for m in cx], C_MONO, "v", rng=rng)
vDq = scatter_group(ax, 4, [m["tm"]["AB_vs_1KX5_CD"]["tm_norm_query"] for m in dec], "#9AA4B1", "s", rng=rng)
vDt = scatter_group(ax, 5, [m["tm"]["AB_vs_1KX5_CD"]["tm_norm_target"] for m in dec], "#9AA4B1", "v", rng=rng)
label_x(ax, [f"COMPLEX\nA vs C\n{vA.min():.3f}–{vA.max():.3f}",
             f"COMPLEX\nB vs D\n{vB.min():.3f}–{vB.max():.3f}",
             f"COMPLEX\nAB–CD q\n{vQ.min():.3f}–{vQ.max():.3f}",
             f"COMPLEX\nAB–CD t\n{vT.min():.3f}–{vT.max():.3f}",
             f"DECOY\nAB–CD q\n{vDq.min():.3f}–{vDq.max():.3f}",
             f"DECOY\nAB–CD t\n{vDt.min():.3f}–{vDt.max():.3f}"], fs=5.7)
style(ax, "C  COMPLEX vs DECOY TM vs 1KX5 C+D", "TM-score", (0.30, 0.86))
ax.text(0.02, 0.035, f"complex RMSD {T['summary']['complex']['tm_AB_vs_1KX5_CD_rmsd'][0]:.2f}–"
        f"{T['summary']['complex']['tm_AB_vs_1KX5_CD_rmsd'][1]:.2f} Å vs decoy "
        f"{T['summary']['decoy']['tm_AB_vs_1KX5_CD_rmsd'][0]:.2f}–{T['summary']['decoy']['tm_AB_vs_1KX5_CD_rmsd'][1]:.2f} Å",
        transform=ax.transAxes, fontsize=6.0, color="#333333")

# ---------------- D  all-atom pLDDT paired
ax = axes[1, 0]
a = [m["plddt"]["A"]["allatom_mean"] for m in mono]
b = [m["plddt"]["A"]["allatom_mean"] for m in cx]
ax.plot([0, 1], [np.mean(a), np.mean(b)], color="#cccccc", lw=0.8, zorder=1)
for i in range(5):
    ax.plot([0, 1], [a[i], b[i]], color="#9aa7b4", lw=0.8, zorder=1)
ax.scatter(np.zeros(5), a, s=34, color=C_MONO, edgecolors="white", zorder=3)
ax.scatter(np.ones(5), b, s=34, color=C_A, edgecolors="white", zorder=3)
ax.set_xlim(-0.35, 1.3)
label_x(ax, [f"MONO\nchain A\n{min(a):.2f}–{max(a):.2f}", f"COMPLEX\nchain A\n{min(b):.2f}–{max(b):.2f}"])
style(ax, "D  all-atom pLDDT: MONO vs COMPLEX chain A (paired)", "pLDDT (all-atom mean)", (80, 86))
ax.text(0.02, 0.035, f"Δ complex − monomer: +{min(T['summary']['plddt_shift_complex_minus_monomer']['allatom']):.2f} "
        f"to +{max(T['summary']['plddt_shift_complex_minus_monomer']['allatom']):.2f} (5/5 positive)",
        transform=ax.transAxes, fontsize=6.2, color="#333333")

# ---------------- E  CA pLDDT paired
ax = axes[1, 1]
a = [m["plddt"]["A"]["ca_mean"] for m in mono]
b = [m["plddt"]["A"]["ca_mean"] for m in cx]
for i in range(5):
    ax.plot([0, 1], [a[i], b[i]], color="#9aa7b4", lw=0.8, zorder=1)
ax.scatter(np.zeros(5), a, s=34, color=C_MONO, edgecolors="white", zorder=3)
ax.scatter(np.ones(5), b, s=34, color=C_A, edgecolors="white", zorder=3)
ax.set_xlim(-0.35, 1.3)
label_x(ax, [f"MONO\nchain A\n{min(a):.2f}–{max(a):.2f}", f"COMPLEX\nchain A\n{min(b):.2f}–{max(b):.2f}"])
style(ax, "E  Cα pLDDT: MONO vs COMPLEX chain A (paired)", "pLDDT (Cα mean)", (86, 89.5))
ax.text(0.02, 0.035, "Δ Cα: +0.83 to −0.23 (mixed) — all-atom and Cα comparisons kept separate",
        transform=ax.transAxes, fontsize=6.2, color="#333333")

# ---------------- F  all eight 1KX5 histone chains
ax = axes[1, 2]
order = [("H2A_C", "H2A\nC"), ("H2A_G", "H2A\nG"), ("H2B_D", "H2B\nD"), ("H2B_H", "H2B\nH"),
         ("H3_A", "H3\nA"), ("H3_E", "H3\nE"), ("H4_B", "H4\nB"), ("H4_F", "H4\nF")]
class_col = {"H2A": C_MONO, "H2B": C_A, "H3": C_B, "H4": C_S}
for i, (k, lab) in enumerate(order):
    v = [m["tm"][k]["tm_norm_query"] for m in mono]
    c = class_col[lab.split("\n")[0]]
    ax.bar(i, np.mean(v), color=c, alpha=0.75, width=0.62, edgecolor="white")
    ax.scatter(np.full(5, i) + rng.uniform(-0.12, 0.12, 5), v, s=10, color="#222222", zorder=4)
    ax.text(i, np.mean(v) + 0.012, f"{np.mean(v):.2f}", ha="center", fontsize=5.9, color="#333333")
label_x(ax, [lab for _, lab in order], fs=6.4)
style(ax, "F  MONO TM vs 8 1KX5 histone chains", "TM-score (query norm.)", (0.45, 0.85))
ax.text(0.02, 0.035, "H2A C/G 0.737–0.777 · H2B 0.615–0.660\nH3 0.590–0.599 · H4 0.559–0.611",
        transform=ax.transAxes, fontsize=5.9, color="#333333")

fig.suptitle("Figure 2 · Fold comparison: template-free AF3 H2A core (106 aa) vs AFDB v6 549–654 and PDB 1KX5 histone chains (auth_asym_id)\n"
             "TM-align (tmtools) on observed Cα coordinates; both normalisations reported; no coordinates redistributed",
             fontsize=10.0, fontweight="bold", x=0.01, ha="left", y=0.995)
fig.text(0.01, 0.006,
         "One point per model (n = 5 per job; single seed). query norm. = TM normalised by the model length; target norm. = by the 1KX5 chain length (128 C for H2A, 122 D for H2B, 135 for H3, 102 for H4; C+D = 250).\n"
         "AFDB v6 = AF-A0A1I2WKQ9-F1-model_v6 549–654 (template-based; four H2A templates 1ID3 C, 1U35 G, 5Z23 C, 2F8N G). AF3 = template-free (0 template records).\n"
         "Derived from AlphaFold Server output and AlphaFold DB — AlphaFold Server Output Terms of Use apply; no coordinates redistributed.",
         fontsize=6.3, color="#555555")
fig.tight_layout(rect=[0, 0.045, 1, 0.945])
fig.savefig(os.path.join(FIG, "fig2_fold_comparison_tm_and_plddt.png"), dpi=300)
fig.savefig(os.path.join(FIG, "fig2_fold_comparison_tm_and_plddt.pdf"))
print("wrote", os.path.join(FIG, "fig2_fold_comparison_tm_and_plddt.png"))
