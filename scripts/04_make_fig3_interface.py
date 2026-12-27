#!/usr/bin/env python3
# 업데이트: 2026-12-27 15:58 KST
"""04_make_fig3_interface.py — Figure 3.

Interface of the template-free AF3 complex (chain A = #270 H2A core 106 aa,
chain B = Xenopus H2B P02281 126 aa; seed 270002, 5 models).

Panels:
  A  PAE heatmap of model 0 (232 x 232; chain boundary at 106), A->B / B->A minima marked
  B  interface-residue occupancy along H2A core (chain A, 1-106), 5 models
  C  interface-residue occupancy along H2B (chain B, 1-126), 5 models
  D  per-model interface counts: residue pairs, interface residues A / B
  E  1KX5 C-D crystal interface concordance after sequence mapping (%)
  F  interaction counts per model (salt bridges, side-chain polar, backbone H-bonds)

Reads results/af3_15model_table.json, results/af3_summary.json and (only for panel A)
the raw AF3 full-data PAE of model 0 under research/cis-h2a-270/af3_h2a_xenh2b_complex/
(--research-root). No coordinate or matrix file is copied into the package.
Writes figures/fig3_h2a_core_h2b_interface.png (300 dpi) and .pdf.
"""
import argparse
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PKG))
RES = os.path.join(PKG, "results")
FIG = os.path.join(PKG, "figures")
os.makedirs(FIG, exist_ok=True)

C_A = "#4C78A8"
C_B = "#8C5FB0"
C_S = "#E08214"
C_MONO = "#1B7837"
C_REF = "#B05A3C"
GREY = "#666666"


def style(ax, title, ylabel, ylim=None):
    ax.set_title(title, loc="left", fontweight="bold", fontsize=9.0)
    if ylabel:
        ax.set_ylabel(ylabel, fontsize=7.8)
    if ylim:
        ax.set_ylim(*ylim)
    ax.grid(axis="y", alpha=0.16)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--research-root", default=os.path.join(ROOT, "research", "cis-h2a-270"))
    args = ap.parse_args()
    rroot = args.research_root

    T = json.load(open(os.path.join(RES, "af3_15model_table.json"), encoding="utf-8"))
    S = json.load(open(os.path.join(RES, "af3_summary.json"), encoding="utf-8"))
    cx = T["complex"]["models"]
    ci = T["complex"]["core_interface"]

    fig, axes = plt.subplots(2, 3, figsize=(13.0, 8.6))
    rng = np.random.default_rng(271)

    # ---------------- A  PAE heatmap (model 0)
    ax = axes[0, 0]
    fd_path = os.path.join(rroot, "af3_h2a_xenh2b_complex",
                           "fold_cis270_duganella_h2a_core_xenh2b_complex_full_data_0.json")
    fd = json.load(open(fd_path, encoding="utf-8"))
    pae = np.array(fd["pae"], dtype=float)
    im = ax.imshow(pae, cmap="magma_r", vmin=0, vmax=30, interpolation="nearest", aspect="auto")
    ax.axhline(105.5, color="white", lw=1.0)
    ax.axvline(105.5, color="white", lw=1.0)
    ax.set_xticks([53, 106 + 63])
    ax.set_xticklabels(["A: 1–106\n(H2A core)", "B: 1–126\n(Xenopus H2B)"], fontsize=6.4)
    ax.set_yticks([53, 106 + 63])
    ax.set_yticklabels(["A 1–106", "B 1–126"], fontsize=6.4)
    p = cx[0]["pae"]
    ax.text(106 + 4, 18, f"A→B min {p['summary_min_A_to_B']:.2f} Å\n@ A{p['min_res_A_to_B'][0]}–B{p['min_res_A_to_B'][1]}",
            color="white", fontsize=5.9, va="top")
    ax.text(4, 106 + 116, f"B→A min {p['summary_min_B_to_A']:.2f} Å\n@ B{p['min_res_B_to_A'][0]}–A{p['min_res_B_to_A'][1]}",
            color="white", fontsize=5.9, va="bottom")
    cb = plt.colorbar(im, ax=ax, fraction=0.046, pad=0.03)
    cb.set_label("PAE (Å)", fontsize=6.6)
    cb.ax.tick_params(labelsize=6)
    ax.set_title("A  PAE heatmap (model 0, 232 × 232 tokens)", loc="left", fontweight="bold", fontsize=9.0)

    # ---------------- B  H2A core interface occupancy
    ax = axes[0, 1]
    occA = np.zeros(106, dtype=int)
    for m in cx:
        for r in m["interface"]["res_A"]:
            occA[r - 1] += 1
    coreA = set(ci["res_A_5of5"])
    colorsA = [C_A if (i + 1) in coreA else ("#9fc3e0" if occA[i] > 0 else "#e6e9ee") for i in range(106)]
    ax.bar(np.arange(1, 107), occA, color=colorsA, width=0.9, edgecolor="none")
    ax.set_xlim(0, 107)
    ax.set_ylim(0, 5.6)
    ax.set_yticks([0, 1, 2, 3, 4, 5])
    ax.set_xlabel("H2A core residue (chain A, 1–106)", fontsize=7.6)
    style(ax, "B  H2A-core interface residues across 5 models", "models in contact", (0, 5.6))
    ax.text(0.02, 0.94, f"{ci['n_res_A_5of5']} residues in 5/5 models (dark blue); "
            f"{ci['n_res_A_5of5']} of 106 = {100 * ci['n_res_A_5of5'] / 106:.0f}%",
            transform=ax.transAxes, fontsize=6.2, color="#333333", va="top")

    # ---------------- C  H2B interface occupancy
    ax = axes[0, 2]
    occB = np.zeros(126, dtype=int)
    for m in cx:
        for r in m["interface"]["res_B"]:
            occB[r - 1] += 1
    coreB = set(ci["res_B_5of5"])
    colorsB = [C_B if (i + 1) in coreB else ("#cdb8e0" if occB[i] > 0 else "#e6e9ee") for i in range(126)]
    ax.bar(np.arange(1, 127), occB, color=colorsB, width=0.9, edgecolor="none")
    ax.set_xlim(0, 127)
    ax.set_ylim(0, 5.6)
    ax.set_yticks([0, 1, 2, 3, 4, 5])
    ax.set_xlabel("Xenopus H2B residue (chain B, 1–126)", fontsize=7.6)
    style(ax, "C  H2B interface residues across 5 models", "models in contact", (0, 5.6))
    ax.text(0.02, 0.94, f"{ci['n_res_B_5of5']} residues in 5/5 models (dark purple); "
            f"{ci['n_res_B_5of5']} of 126 = {100 * ci['n_res_B_5of5'] / 126:.0f}%",
            transform=ax.transAxes, fontsize=6.2, color="#333333", va="top")

    # ---------------- D  interface counts per model
    ax = axes[1, 0]
    groups = [
        ("Residue pairs\n≤4.5 Å", [m["interface"]["n_residue_pairs"] for m in cx], C_S, "s"),
        ("Interface res.\nchain A", [m["interface"]["n_iface_res_A"] for m in cx], C_A, "o"),
        ("Interface res.\nchain B", [m["interface"]["n_iface_res_B"] for m in cx], C_B, "o"),
    ]
    for i, (lab, v, col, mk) in enumerate(groups):
        v = np.asarray(v, float)
        ax.scatter(i + rng.uniform(-0.13, 0.13, 5), v, s=34, color=col, marker=mk,
                   edgecolors="white", linewidths=0.7, zorder=3)
        ax.plot([i - 0.24, i + 0.24], [v.mean()] * 2, color=col, lw=1.9)
        ax.text(i, 172, f"{v.min():.0f}–{v.max():.0f}", ha="center", fontsize=6.5, color="#333333")
    ax.set_xticks(range(3))
    ax.set_xticklabels([g[0] for g in groups], fontsize=6.6)
    style(ax, "D  H2A core–H2B interface size per model", "count", (0, 185))
    ax.text(0.02, 0.035, f"min heavy-atom distance 2.49–2.73 Å · min backbone 2.69–2.75 Å · "
            f"5/5 core pairs {ci['n_pairs_5of5']}", transform=ax.transAxes, fontsize=6.0, color="#333333")

    # ---------------- E  1KX5 crystal interface concordance
    ax = axes[1, 1]
    kx = S["kx_crystal_interface"]
    nC = len(kx["res_C"])
    nD = len(kx["res_D"])
    ovC = [m["kx_concordance"]["overlap_with_kx_C"] for m in cx]
    ovD = [m["kx_concordance"]["overlap_with_kx_D"] for m in cx]
    pC = [100 * x / nC for x in ovC]
    pD = [100 * x / nD for x in ovD]
    ax.bar(0, np.mean(pC), color=C_A, alpha=0.78, width=0.6)
    ax.bar(1, np.mean(pD), color=C_B, alpha=0.78, width=0.6)
    ax.scatter(np.full(5, 0) + rng.uniform(-0.12, 0.12, 5), pC, s=22, color="#222222", zorder=4)
    ax.scatter(np.full(5, 1) + rng.uniform(-0.12, 0.12, 5), pD, s=22, color="#222222", zorder=4)
    ax.text(0, 110, f"{min(ovC)}–{max(ovC)} / {nC}\n({min(pC):.0f}–{max(pC):.0f}%)",
            ha="center", fontsize=6.4, color="#333333")
    ax.text(1, 110, f"{min(ovD)}–{max(ovD)} / {nD}\n({min(pD):.0f}–{max(pD):.0f}%)",
            ha="center", fontsize=6.4, color="#333333")
    ax.set_xticks([0, 1])
    ax.set_xticklabels([f"1KX5 C interface\n({nC} residues)", f"1KX5 D interface\n({nD} residues)"], fontsize=6.6)
    style(ax, "E  1KX5 C–D crystal interface recovered", "overlap with crystal interface (%)",
          (0, 128))
    ax.text(0.02, 0.035, "global BLOSUM62 mapping; 152 crystal residue pairs ≤4.5 Å",
            transform=ax.transAxes, fontsize=6.0, color="#333333")

    # ---------------- F  interaction counts
    ax = axes[1, 2]
    groups = [
        ("Salt bridges\n≤4.0 Å", [m["interface"]["salt_bridges"] for m in cx], C_REF, "D"),
        ("Side-chain polar\n≤3.5 Å", [m["interface"]["sidechain_polar"] for m in cx], C_S, "s"),
        ("Backbone\nH-bonds ≤3.5 Å", [m["interface"]["backbone_hbonds"] for m in cx], C_MONO, "o"),
    ]
    for i, (lab, v, col, mk) in enumerate(groups):
        v = np.asarray(v, float)
        ax.scatter(i + rng.uniform(-0.13, 0.13, 5), v, s=34, color=col, marker=mk,
                   edgecolors="white", linewidths=0.7, zorder=3)
        ax.plot([i - 0.24, i + 0.24], [v.mean()] * 2, color=col, lw=1.9)
        ax.text(i, 10.2, f"{v.min():.0f}–{v.max():.0f}", ha="center", fontsize=6.5, color="#333333")
    ax.set_xticks(range(3))
    ax.set_xticklabels([g[0] for g in groups], fontsize=6.6)
    style(ax, "F  Inter-chain interactions per model", "residue-pair count", (0, 11))
    ax.text(0.02, 0.035, f"interface PAE over contact pairs: mean {S['summary']['complex']['interface_pae_mean'][0]:.2f}–"
            f"{S['summary']['complex']['interface_pae_mean'][1]:.2f} Å, median "
            f"{S['summary']['complex']['interface_pae_median'][0]:.1f}–{S['summary']['complex']['interface_pae_median'][1]:.1f} Å",
            transform=ax.transAxes, fontsize=6.0, color="#333333")

    fig.suptitle("Figure 3 · Template-free AF3 H2A core (chain A, 106 aa) + Xenopus H2B P02281 (chain B, 126 aa) interface — 5 models, seed 270002\n"
                 "PAE minimum 0.81–0.82 Å (A→B) / 0.85–0.87 Å (B→A); 155–161 contact pairs; canonical 1KX5 H2A–H2B interface recovered",
                 fontsize=9.8, fontweight="bold", x=0.01, ha="left", y=0.995)
    fig.text(0.01, 0.006,
             "Interface residue: any heavy atom ≤4.5 Å to the partner chain; residue pair: minimum heavy-atom distance ≤4.5 Å. Panel A uses the raw AF3 PAE matrix of model 0 (not redistributed).\n"
             "1KX5 chains C (H2A) and D (H2B), auth_asym_id; crystal interface 55 C + 58 D residues, 152 pairs. Mapping by global BLOSUM62 alignment (A vs C 50/105 identity, B vs D 121/122).\n"
             "Derived from AlphaFold Server output — AlphaFold Server Output Terms of Use apply; no coordinates redistributed. Script: scripts/04_make_fig3_interface.py. Shuffled-decoy contrast: Figure 5.",
             fontsize=6.3, color="#555555")
    fig.tight_layout(rect=[0, 0.048, 1, 0.945])
    fig.savefig(os.path.join(FIG, "fig3_h2a_core_h2b_interface.png"), dpi=300)
    fig.savefig(os.path.join(FIG, "fig3_h2a_core_h2b_interface.pdf"))
    print("wrote", os.path.join(FIG, "fig3_h2a_core_h2b_interface.png"))


if __name__ == "__main__":
    main()
