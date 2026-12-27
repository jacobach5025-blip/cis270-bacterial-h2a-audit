#!/usr/bin/env python3
# 업데이트: 2026-12-27 16:14 KST
"""06_make_fig5_decoy_contrast.py — Figure 5.

Composition-matched shuffled H2A decoy negative control (seed 270003) vs the real
#270 H2A core complex (seed 270002). Both jobs pair chain A (106 aa) with the same
Xenopus H2B P02281 (chain B, 126 aa). The decoy has identical amino-acid composition
to the true H2A core, E1 fixed, 7/106 = 6.6 % sequence identity.

Panels (one point per model):
  A  ipTM and pTM — complex vs decoy
  B  chain-pair PAE minimum (A->B, B->A) — complex vs decoy
  C  all-atom pLDDT (chain A, chain B) — complex vs decoy
  D  interface contact pairs <= 4.5 A — complex vs decoy (contact count alone misleads)
  E  TM-align vs 1KX5 C+D (query / target norm.) — complex vs decoy
  F  interface PAE (mean over contact pairs) and cross-chain PAE median — complex vs decoy

Reads results/af3_15model_table.json and results/af3_summary.json.
Writes figures/fig5_shuffled_decoy_negative_control.png (300 dpi) and .pdf.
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
S = json.load(open(os.path.join(RES, "af3_summary.json"), encoding="utf-8"))["summary"]
cx = T["complex"]["models"]
dec = T["decoy"]["models"]

C_REAL = "#1B7837"
C_REAL_B = "#4C78A8"
C_DEC = "#9AA4B1"
C_DEC_B = "#C9A227"
C_PAE = "#E08214"
GREY = "#666666"


def scatter_group(ax, x, vals, color, marker="o", rng=None, jitter=0.13):
    vals = np.asarray(vals, dtype=float)
    rng = rng or np.random.default_rng(5)
    ax.scatter(x + rng.uniform(-jitter, jitter, len(vals)), vals, s=34, color=color, marker=marker,
               edgecolors="white", linewidths=0.7, zorder=3)
    ax.plot([x - 0.24, x + 0.24], [vals.mean()] * 2, color=color, lw=1.9, zorder=2)
    return vals


def style(ax, title, ylabel, ylim):
    ax.set_title(title, loc="left", fontweight="bold", fontsize=9.0)
    ax.set_ylabel(ylabel, fontsize=7.9)
    ax.set_ylim(*ylim)
    ax.grid(axis="y", alpha=0.16)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def label_x(ax, texts, fs=6.5):
    ax.set_xticks(range(len(texts)))
    ax.set_xticklabels(texts, fontsize=fs)


fig, axes = plt.subplots(2, 3, figsize=(13.4, 8.8))
rng = np.random.default_rng(273)

# ---------------- A  ipTM / pTM
ax = axes[0, 0]
g = [
    ("COMPLEX\nipTM", [m["iptm"] for m in cx], C_REAL, "s"),
    ("DECOY\nipTM", [m["iptm"] for m in dec], C_DEC, "s"),
    ("COMPLEX\npTM", [m["ptm"] for m in cx], C_REAL_B, "o"),
    ("DECOY\npTM", [m["ptm"] for m in dec], C_DEC, "o"),
]
for i, (lab, v, col, mk) in enumerate(g):
    v = scatter_group(ax, i, v, col, mk, rng)
    ax.text(i, 0.855, f"{v.min():.2f}–{v.max():.2f}", ha="center", fontsize=6.4, color="#333333")
ax.axhline(0.8, color=GREY, ls="--", lw=0.8)
ax.text(3.44, 0.81, "0.8 high", fontsize=5.9, color=GREY, ha="right")
label_x(ax, [x[0] for x in g])
style(ax, "A  Interface / fold confidence: ipTM and pTM", "score", (0, 0.92))
ax.text(0.02, 0.035, f"ipTM gap +{S['separation_complex_vs_decoy']['iptm_gap'][0]:.2f} to "
        f"+{S['separation_complex_vs_decoy']['iptm_gap'][1]:.2f} (complete 5/5 separation)",
        transform=ax.transAxes, fontsize=6.0, color="#333333")

# ---------------- B  PAE minimum
ax = axes[0, 1]
g = [
    ("COMPLEX\nA→B", [m["chain_pair_pae_min"][0][1] for m in cx], C_PAE, "s"),
    ("COMPLEX\nB→A", [m["chain_pair_pae_min"][1][0] for m in cx], C_REAL_B, "D"),
    ("DECOY\nA→B", [m["chain_pair_pae_min"][0][1] for m in dec], C_DEC, "s"),
    ("DECOY\nB→A", [m["chain_pair_pae_min"][1][0] for m in dec], C_DEC, "D"),
]
for i, (lab, v, col, mk) in enumerate(g):
    v = scatter_group(ax, i, v, col, mk, rng)
    ax.text(i, 13.5, f"{v.min():.2f}–{v.max():.2f}", ha="center", fontsize=6.2, color="#333333")
label_x(ax, [x[0] for x in g])
style(ax, "B  Chain-pair PAE minimum (summary file)", "PAE minimum (Å)", (0, 15))
ax.text(0.02, 0.97, "complex 0.81–0.87 Å vs decoy 9.58–12.03 Å (raw matrix 0.8/0.9 vs 9.6–12.0)",
        transform=ax.transAxes, fontsize=5.9, color="#333333", va="top")

# ---------------- C  all-atom pLDDT
ax = axes[0, 2]
g = [
    ("COMPLEX\nchain A", [m["plddt"]["A"]["allatom_mean"] for m in cx], C_REAL, "o"),
    ("DECOY\nchain A", [m["plddt"]["A"]["allatom_mean"] for m in dec], C_DEC, "o"),
    ("COMPLEX\nchain B", [m["plddt"]["B"]["allatom_mean"] for m in cx], C_REAL_B, "v"),
    ("DECOY\nchain B", [m["plddt"]["B"]["allatom_mean"] for m in dec], C_DEC_B, "v"),
]
for i, (lab, v, col, mk) in enumerate(g):
    v = scatter_group(ax, i, v, col, mk, rng)
    ax.text(i, 90.5, f"{v.min():.1f}–{v.max():.1f}", ha="center", fontsize=6.2, color="#333333")
ax.axhline(70, color=GREY, ls=":", lw=0.8)
ax.axhline(50, color=GREY, ls=":", lw=0.8)
label_x(ax, [x[0] for x in g], fs=6.2)
style(ax, "C  all-atom pLDDT (every heavy atom)", "pLDDT", (25, 95))
ax.text(0.02, 0.035, "decoy chain A 35.1–39.4 (unfolded) vs complex chain A 83.8–84.4",
        transform=ax.transAxes, fontsize=6.0, color="#333333")

# ---------------- D  interface contacts
ax = axes[1, 0]
vC = scatter_group(ax, 0, [m["interface"]["n_residue_pairs"] for m in cx], C_REAL, "s", rng)
vD = scatter_group(ax, 1, [m["interface"]["n_residue_pairs"] for m in dec], C_DEC, "s", rng)
ax.text(0, 172, f"{vC.min():.0f}–{vC.max():.0f}", ha="center", fontsize=6.5, color="#333333")
ax.text(1, 172, f"{vD.min():.0f}–{vD.max():.0f}", ha="center", fontsize=6.5, color="#333333")
label_x(ax, ["COMPLEX\nresidue pairs ≤4.5 Å", "DECOY\nresidue pairs ≤4.5 Å"])
style(ax, "D  Interface contact pairs (heavy atom ≤ 4.5 Å)", "count", (0, 190))
ax.text(0.02, 0.035, "unfolded decoy still makes 59–121 contacts (min 1.26–2.48 Å) — distance/count alone is not a test",
        transform=ax.transAxes, fontsize=5.8, color="#333333")

# ---------------- E  TM vs 1KX5 C+D
ax = axes[1, 1]
g = [
    ("COMPLEX\nq norm.", [m["tm"]["AB_vs_1KX5_CD"]["tm_norm_query"] for m in cx], C_REAL, "s"),
    ("COMPLEX\nt norm.", [m["tm"]["AB_vs_1KX5_CD"]["tm_norm_target"] for m in cx], C_REAL_B, "v"),
    ("DECOY\nq norm.", [m["tm"]["AB_vs_1KX5_CD"]["tm_norm_query"] for m in dec], C_DEC, "s"),
    ("DECOY\nt norm.", [m["tm"]["AB_vs_1KX5_CD"]["tm_norm_target"] for m in dec], C_DEC, "v"),
]
for i, (lab, v, col, mk) in enumerate(g):
    v = scatter_group(ax, i, v, col, mk, rng)
    ax.text(i, 0.575, f"{v.min():.3f}–{v.max():.3f}", ha="center", fontsize=6.2, color="#333333")
label_x(ax, [x[0] for x in g], fs=6.2)
style(ax, "E  TM-align vs 1KX5 C+D (H2A–H2B dimer)", "TM-score", (0.30, 0.62))
ax.text(0.02, 0.035, f"complex RMSD {S['complex']['tm_AB_vs_1KX5_CD_rmsd'][0]:.2f}–"
        f"{S['complex']['tm_AB_vs_1KX5_CD_rmsd'][1]:.2f} Å vs decoy "
        f"{S['decoy']['tm_AB_vs_1KX5_CD_rmsd'][0]:.2f}–{S['decoy']['tm_AB_vs_1KX5_CD_rmsd'][1]:.2f} Å",
        transform=ax.transAxes, fontsize=6.0, color="#333333")

# ---------------- F  interface PAE
ax = axes[1, 2]
g = [
    ("COMPLEX\niface PAE\nmean", [m["interface"]["interface_pae_mean"] for m in cx], C_REAL_B, "o"),
    ("DECOY\niface PAE\nmean", [m["interface"]["interface_pae_mean"] for m in dec], C_DEC, "o"),
    ("COMPLEX\ncross-chain\nmedian", [m["pae"]["A_to_B_median"] for m in cx], C_PAE, "s"),
    ("DECOY\ncross-chain\nmedian", [m["pae"]["A_to_B_median"] for m in dec], C_DEC, "s"),
]
for i, (lab, v, col, mk) in enumerate(g):
    v = scatter_group(ax, i, v, col, mk, rng)
    ax.text(i, 28.3, f"{v.min():.1f}–{v.max():.1f}", ha="center", fontsize=6.2, color="#333333")
label_x(ax, [x[0] for x in g], fs=5.8)
style(ax, "F  Interface PAE and cross-chain median", "PAE (Å)", (0, 35))
ax.text(0.02, 0.97, "iface PAE: complex 1.82–1.98 vs decoy 16.33–19.50 Å",
        transform=ax.transAxes, fontsize=5.9, color="#333333", va="top")

fig.suptitle("Figure 5 · Composition-matched shuffled H2A decoy negative control (seed 270003) vs real #270 H2A core complex (seed 270002) — 15-model audit\n"
             "Decoy: same amino-acid composition as the true 106-aa core, E1 fixed, 7/106 (6.6 %) identical positions; same Xenopus H2B chain B; useStructureTemplate = false",
             fontsize=9.2, fontweight="bold", x=0.01, ha="left", y=0.995)
fig.text(0.01, 0.006,
         "One point per model (n = 5 per job; single seed). ipTM/pTM/PAE from summary_confidences; pLDDT from mmCIF B_iso_or_equiv; contacts recomputed from mmCIF; TM-align (tmtools) on Cα.\n"
         "The decoy is unfolded (chain A pLDDT 35–39), so this control excludes composition/charge random sticking as a sufficient explanation of the real interface, but it is NOT a folded non-H2A histone-fold control (H3/H4/bacterial histone) — still unrun.\n"
         "Derived from AlphaFold Server output — AlphaFold Server Output Terms of Use apply; no coordinates redistributed. Script: scripts/06_make_fig5_decoy_contrast.py.",
         fontsize=6.2, color="#555555")
fig.tight_layout(rect=[0, 0.045, 1, 0.945])
fig.savefig(os.path.join(FIG, "fig5_shuffled_decoy_negative_control.png"), dpi=300)
fig.savefig(os.path.join(FIG, "fig5_shuffled_decoy_negative_control.pdf"))
print("wrote", os.path.join(FIG, "fig5_shuffled_decoy_negative_control.png"))
