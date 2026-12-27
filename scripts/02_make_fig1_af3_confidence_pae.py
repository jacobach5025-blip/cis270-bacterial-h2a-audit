#!/usr/bin/env python3
# 업데이트: 2026-12-27 16:12 KST
"""02_make_fig1_af3_confidence_pae.py — Figure 1.

Template-free AlphaFold Server 15-model characterization of the #270 H2A core
(A0A1I2WKQ9 549-654, 106 aa): 3 jobs x 5 models.
  MONO    seed 270001   chain A 106 aa
  COMPLEX seed 270002   chain A 106 aa + Xenopus H2B P02281 126 aa (232 aa)
  DECOY   seed 270003   shuffled H2A decoy (same composition, E1 fixed, 6.6 % identity)
                        + Xenopus H2B P02281 126 aa (232 aa)

Panels (one point per model):
  A  pTM / ipTM — monomer pTM; complex pTM, chain pTM A/B, ipTM; decoy pTM, ipTM
  B  all-atom pLDDT (monomer A; complex A; complex B; complex all; decoy A; decoy B)
  C  C-alpha pLDDT (same groups)
  D  summary PAE minimum — monomer intra-chain; complex A->B, B->A; decoy A->B, B->A
  E  interface contact counts (<= 4.5 A) — complex and decoy: residue pairs, interface residues A/B
  F  cross-chain PAE distribution — fraction of 106 x 126 pairs < 5 / < 10 / < 20 A
     (complex A->B vs decoy A->B)

Reads results/af3_15model_table.json and results/af3_summary.json.
Writes figures/fig1_af3_template_free_15models.png (300 dpi) and .pdf.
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
C_D = "#9AA4B1"
C_REF = "#B05A3C"
GREY = "#666666"


def scatter_group(ax, x, vals, color, marker="o", label=None, jitter=0.13, rng=None):
    vals = np.asarray([v for v in vals if v is not None and not (isinstance(v, float) and np.isnan(v))], dtype=float)
    rng = rng or np.random.default_rng(11)
    xx = x + rng.uniform(-jitter, jitter, len(vals))
    ax.scatter(xx, vals, s=32, color=color, marker=marker, edgecolors="white", linewidths=0.7, zorder=3, label=label)
    ax.plot([x - 0.24, x + 0.24], [vals.mean()] * 2, color=color, lw=1.9, zorder=2)
    return vals


def style(ax, title, ylabel, ylim):
    ax.set_title(title, loc="left", fontweight="bold", fontsize=9.1)
    ax.set_ylabel(ylabel, fontsize=8.0)
    ax.set_ylim(*ylim)
    ax.grid(axis="y", alpha=0.16)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def label_x(ax, texts, fs=6.3):
    ax.set_xticks(range(len(texts)))
    ax.set_xticklabels(texts, fontsize=fs)


fig, axes = plt.subplots(2, 3, figsize=(13.6, 8.8))
rng = np.random.default_rng(270)

# ---------------- A  pTM / ipTM
ax = axes[0, 0]
v1 = scatter_group(ax, 0, [m["ptm"] for m in mono], C_MONO, rng=rng)
v2 = scatter_group(ax, 1, [m["ptm"] for m in cx], C_A, rng=rng)
v3 = scatter_group(ax, 2, [m["chain_ptm"][0] for m in cx], C_A, "^", rng=rng)
v4 = scatter_group(ax, 3, [m["chain_ptm"][1] for m in cx], C_B, "v", rng=rng)
v5 = scatter_group(ax, 4, [m["iptm"] for m in cx], C_S, "s", rng=rng)
v6 = scatter_group(ax, 5, [m["ptm"] for m in dec], C_D, "o", rng=rng)
v7 = scatter_group(ax, 6, [m["iptm"] for m in dec], C_D, "s", rng=rng)
ax.axhline(0.8, color=GREY, ls="--", lw=0.8)
ax.axhline(0.5, color=GREY, ls=":", lw=0.8)
ax.text(6.44, 0.81, "0.8 high", fontsize=6.0, color=GREY, ha="right")
ax.text(6.44, 0.51, "0.5 low-confidence", fontsize=6.0, color=GREY, ha="right")
label_x(ax, [f"MONO\npTM\n{v1.min():.2f}", f"COMPLEX\npTM\n{v2.min():.2f}–{v2.max():.2f}",
             f"Complex\nA pTM\n{v3.min():.2f}", f"Complex\nB pTM\n{v4.min():.2f}",
             f"Complex\nipTM\n{v5.min():.2f}–{v5.max():.2f}",
             f"DECOY\npTM\n{v6.min():.2f}–{v6.max():.2f}", f"DECOY\nipTM\n{v7.min():.2f}–{v7.max():.2f}"], fs=5.7)
style(ax, "A  Prediction confidence (pTM / ipTM)", "score", (0, 1.08))
ax.text(0.02, 0.035, "3 jobs × 5 models, one seed each (270001 / 270002 / 270003)", transform=ax.transAxes,
        fontsize=6.0, color="#333333")

# ---------------- B  all-atom pLDDT
ax = axes[0, 1]
v1 = scatter_group(ax, 0, [m["plddt"]["A"]["allatom_mean"] for m in mono], C_MONO, rng=rng)
v2 = scatter_group(ax, 1, [m["plddt"]["A"]["allatom_mean"] for m in cx], C_A, rng=rng)
v3 = scatter_group(ax, 2, [m["plddt"]["B"]["allatom_mean"] for m in cx], C_B, rng=rng)
v4 = scatter_group(ax, 3, [m["plddt"]["ALL"]["allatom_mean"] for m in cx], C_A, "s", rng=rng)
v5 = scatter_group(ax, 4, [m["plddt"]["A"]["allatom_mean"] for m in dec], C_D, rng=rng)
v6 = scatter_group(ax, 5, [m["plddt"]["B"]["allatom_mean"] for m in dec], C_D, "v", rng=rng)
ax.axhline(70, color=GREY, ls=":", lw=0.8)
ax.axhline(90, color=GREY, ls="--", lw=0.8)
ax.text(5.44, 70.6, "70", fontsize=6.0, color=GREY, ha="right")
ax.text(5.44, 90.6, "90", fontsize=6.0, color=GREY, ha="right")
label_x(ax, [f"MONO\nchain A\n{v1.min():.2f}–{v1.max():.2f}", f"COMPLEX\nchain A\n{v2.min():.2f}–{v2.max():.2f}",
             f"COMPLEX\nchain B\n{v3.min():.2f}–{v3.max():.2f}", f"COMPLEX\nall\n{v4.min():.2f}–{v4.max():.2f}",
             f"DECOY\nchain A\n{v5.min():.2f}–{v5.max():.2f}", f"DECOY\nchain B\n{v6.min():.2f}–{v6.max():.2f}"], fs=5.9)
style(ax, "B  all-atom pLDDT (mean over every heavy atom)", "pLDDT", (28, 92))
ax.text(0.02, 0.035, "complex chain A exceeds monomer in 5/5 (+0.48 to +1.63); decoy A falls to 35–39",
        transform=ax.transAxes, fontsize=6.0, color="#333333")

# ---------------- C  CA pLDDT
ax = axes[0, 2]
v1 = scatter_group(ax, 0, [m["plddt"]["A"]["ca_mean"] for m in mono], C_MONO, rng=rng)
v2 = scatter_group(ax, 1, [m["plddt"]["A"]["ca_mean"] for m in cx], C_A, rng=rng)
v3 = scatter_group(ax, 2, [m["plddt"]["B"]["ca_mean"] for m in cx], C_B, rng=rng)
v4 = scatter_group(ax, 3, [m["plddt"]["ALL"]["ca_mean"] for m in cx], C_A, "s", rng=rng)
v5 = scatter_group(ax, 4, [m["plddt"]["A"]["ca_mean"] for m in dec], C_D, rng=rng)
v6 = scatter_group(ax, 5, [m["plddt"]["B"]["ca_mean"] for m in dec], C_D, "v", rng=rng)
ax.axhline(70, color=GREY, ls=":", lw=0.8)
ax.axhline(90, color=GREY, ls="--", lw=0.8)
ax.text(5.44, 70.6, "70", fontsize=6.0, color=GREY, ha="right")
ax.text(5.44, 90.6, "90", fontsize=6.0, color=GREY, ha="right")
label_x(ax, [f"MONO\nchain A\n{v1.min():.2f}–{v1.max():.2f}", f"COMPLEX\nchain A\n{v2.min():.2f}–{v2.max():.2f}",
             f"COMPLEX\nchain B\n{v3.min():.2f}–{v3.max():.2f}", f"COMPLEX\nall\n{v4.min():.2f}–{v4.max():.2f}",
             f"DECOY\nchain A\n{v5.min():.2f}–{v5.max():.2f}", f"DECOY\nchain B\n{v6.min():.2f}–{v6.max():.2f}"], fs=5.9)
style(ax, "C  Cα pLDDT (mean over Cα atoms only)", "pLDDT", (32, 93))
ax.text(0.02, 0.035, "same-convention comparisons only: Cα vs Cα, all-atom vs all-atom",
        transform=ax.transAxes, fontsize=6.0, color="#333333")

# ---------------- D  PAE minimum
ax = axes[1, 0]
v1 = scatter_group(ax, 0, [m["chain_pair_pae_min"][0][0] for m in mono], C_MONO, rng=rng)
v2 = scatter_group(ax, 1, [m["chain_pair_pae_min"][0][1] for m in cx], C_S, "s", rng=rng)
v3 = scatter_group(ax, 2, [m["chain_pair_pae_min"][1][0] for m in cx], C_A, "D", rng=rng)
v4 = scatter_group(ax, 3, [m["chain_pair_pae_min"][0][1] for m in dec], C_D, "s", rng=rng)
v5 = scatter_group(ax, 4, [m["chain_pair_pae_min"][1][0] for m in dec], C_D, "D", rng=rng)
ax.axhline(5.0, color=GREY, ls="--", lw=0.8)
ax.text(4.44, 5.3, "5 A", fontsize=6.0, color=GREY, ha="right")
label_x(ax, [f"MONO\nintra\n{v1.min():.2f}", f"COMPLEX\nA→B\n{v2.min():.2f}–{v2.max():.2f}",
             f"COMPLEX\nB→A\n{v3.min():.2f}–{v3.max():.2f}",
             f"DECOY\nA→B\n{v4.min():.2f}–{v4.max():.2f}", f"DECOY\nB→A\n{v5.min():.2f}–{v5.max():.2f}"], fs=6.0)
style(ax, "D  chain-pair PAE minimum (summary file)", "PAE minimum (Å)", (0, 17))
ax.text(0.02, 0.97, "raw matrix (0.1 Å): complex A→B 0.8 · B→A 0.9; decoy A→B 9.9–12.0 · B→A 9.6–11.2",
        transform=ax.transAxes, fontsize=5.9, color="#333333", va="top")

# ---------------- E  interface contacts
ax = axes[1, 1]
v1 = scatter_group(ax, 0, [m["interface"]["n_residue_pairs"] for m in cx], C_S, "s", rng=rng)
v2 = scatter_group(ax, 1, [m["interface"]["n_iface_res_A"] for m in cx], C_A, rng=rng)
v3 = scatter_group(ax, 2, [m["interface"]["n_iface_res_B"] for m in cx], C_B, rng=rng)
v4 = scatter_group(ax, 3, [m["interface"]["n_residue_pairs"] for m in dec], C_D, "s", rng=rng)
v5 = scatter_group(ax, 4, [m["interface"]["n_iface_res_A"] for m in dec], C_D, rng=rng)
v6 = scatter_group(ax, 5, [m["interface"]["n_iface_res_B"] for m in dec], C_D, rng=rng)
label_x(ax, [f"Complex\npairs\n{v1.min():.0f}–{v1.max():.0f}", f"Complex\nres. A\n{v2.min():.0f}–{v2.max():.0f}",
             f"Complex\nres. B\n{v3.min():.0f}–{v3.max():.0f}", f"Decoy\npairs\n{v4.min():.0f}–{v4.max():.0f}",
             f"Decoy\nres. A\n{v5.min():.0f}–{v5.max():.0f}", f"Decoy\nres. B\n{v6.min():.0f}–{v6.max():.0f}"], fs=6.0)
style(ax, "E  Interface size (heavy atom ≤ 4.5 Å)", "count", (0, 190))
ax.text(0.02, 0.035, "decoy is unfolded yet still makes 59–121 contacts — contact count alone misleads",
        transform=ax.transAxes, fontsize=6.0, color="#333333")

# ---------------- F  cross-chain PAE fractions
ax = axes[1, 2]
labels = ["Complex\nA→B <5 Å", "Complex\nA→B <10 Å", "Complex\nA→B <20 Å",
          "Decoy\nA→B <5 Å", "Decoy\nA→B <10 Å", "Decoy\nA→B <20 Å"]
keys = ["A_to_B_frac_lt5", "A_to_B_frac_lt10", "A_to_B_frac_lt20"]
for i, k in enumerate(keys):
    v = scatter_group(ax, i, [100 * m["pae"][k] for m in cx], C_S, "s", rng=rng)
    ax.text(i, 104, f"{v.min():.0f}–{v.max():.0f}%", ha="center", fontsize=5.8, color="#333333")
for i, k in enumerate(keys):
    v = scatter_group(ax, 3 + i, [100 * m["pae"][k] for m in dec], C_D, "s", rng=rng)
    ax.text(3 + i, 104, f"{v.min():.1f}–{v.max():.1f}%", ha="center", fontsize=5.8, color="#333333")
label_x(ax, labels, fs=5.9)
style(ax, "F  Cross-chain PAE below threshold (106×126 pairs)", "% of pairs", (0, 112))
ax.text(0.02, 0.035, f"median cross-chain PAE: complex {T['summary']['complex']['pae_A_to_B_median'][0]:.1f}–"
        f"{T['summary']['complex']['pae_A_to_B_median'][1]:.1f} Å · decoy {T['summary']['decoy']['pae_A_to_B_median'][0]:.1f}–"
        f"{T['summary']['decoy']['pae_A_to_B_median'][1]:.1f} Å", transform=ax.transAxes,
        fontsize=5.9, color="#333333")

fig.suptitle("Figure 1 · Template-free AlphaFold 3 15-model test of the #270 H2A core (A0A1I2WKQ9 549–654, 106 aa) — 3 jobs × 5 models\n"
             "MONO 270001 · COMPLEX (+ Xenopus H2B P02281, 126 aa) 270002 · DECOY (shuffled H2A + H2B) 270003 · useStructureTemplate = false",
             fontsize=9.8, fontweight="bold", x=0.01, ha="left", y=0.995)
fig.text(0.01, 0.006,
         "One point per model (n = 5 per job; models of a job share one seed and are not independent biological replicates). Bar = mean.\n"
         "pTM/ipTM/chain-pTM: AF3 summary_confidences; pLDDT: mmCIF B_iso_or_equiv; PAE: summary chain_pair_pae_min and raw full-data matrix; contacts recomputed from mmCIF (scripts/01_analyze_af3_15models.py).\n"
         "Derived from AlphaFold Server output — subject to the AlphaFold Server Output Terms of Use; no coordinates redistributed.",
         fontsize=6.2, color="#555555")
fig.tight_layout(rect=[0, 0.045, 1, 0.945])
fig.savefig(os.path.join(FIG, "fig1_af3_template_free_15models.png"), dpi=300)
fig.savefig(os.path.join(FIG, "fig1_af3_template_free_15models.pdf"))
print("wrote", os.path.join(FIG, "fig1_af3_template_free_15models.png"))
