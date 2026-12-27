#!/usr/bin/env python3
# 업데이트: 2026-12-27 16:08 KST
"""05_make_fig4_circularity_locus.py — Figure 4.

Phase-1 structural-circularity audit and sediment-locus architecture for #270.

Panels:
  A  AFDB v6 model AF-A0A1I2WKQ9-F1 549-654: 4 `_ma_template_details` records
     (1ID3 C, 1U35 G, 5Z23 C, 2F8N G; all H2A/macroH2A) vs 10 AF3 model CIFs: 0 records
  B  TM contrast: template-based AFDB 0.811 vs template-free AF3 0.737-0.777 (query norm.)
  C  gene30 (686 aa) domain architecture: PF13699 eCIS_core 73-138, PF00125 Histone 594-662;
     AF3 monomer region 549-654 (106 aa)
  D  sediment contig CFAFJS010000015.1 (52,488 bp): CIS structural genes and cargo triad
     gene29/gene30/gene31 (all + strand) — one row per gene (position bar)
  E  AFDB v6 pLDDT profile along 1-654: N-terminal low (1-548 mean 45.99), C-terminal
     H2A core 549-654 mean 79.21
  F  H2A core (106 aa) sequence identity to histone controls and PF00125/PF00808/PF16211
     HMM verdicts

Reads results/phase1_verification.json and (panel E) the AFDB confidence JSON under
research/cis-h2a-270/data/ (--research-root). Writes figures/fig4_template_circularity_and_locus.png
(300 dpi) and .pdf.
"""
import argparse
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PKG))
RES = os.path.join(PKG, "results")
FIG = os.path.join(PKG, "figures")
os.makedirs(FIG, exist_ok=True)

NAVY = "#1B2A41"
C_A = "#4C78A8"
C_B = "#8C5FB0"
C_S = "#E08214"
C_MONO = "#1B7837"
C_REF = "#B05A3C"
GREY = "#666666"


def style(ax, title, ylabel=None, ylim=None):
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

    P = json.load(open(os.path.join(RES, "phase1_verification.json"), encoding="utf-8"))
    T = json.load(open(os.path.join(RES, "af3_15model_table.json"), encoding="utf-8"))
    mono = T["monomer"]["models"]

    fig, axes = plt.subplots(2, 3, figsize=(13.0, 8.8))
    rng = np.random.default_rng(272)

    # ---------------- A  AFDB templates
    ax = axes[0, 0]
    ax.axis("off")
    ax.set_title("A  AFDB v6 templates (4, all H2A / macroH2A)", loc="left",
                 fontweight="bold", fontsize=9.0)
    rows = [
        ("1ID3", "C", "HISTONE H2A.1", "P04911", "yeast nucleosome H2A"),
        ("1U35", "G", "H2A family / macroH2A", "O75367", "macroH2A nucleosome"),
        ("5Z23", "C", "Histone H2A type 1-B/E", "P04908", "human nucleosome H2A"),
        ("2F8N", "G", "Core histone macro-H2A.1", "O75367", "hybrid macroH2A nucleosome"),
    ]
    ax.text(0.0, 0.94, "AF-A0A1I2WKQ9-F1-model_v6.cif · _ma_template_details = 4",
            fontsize=7.0, color=NAVY, fontweight="bold")
    for i, (pdb, ch, desc, uni, ctx) in enumerate(rows):
        y = 0.79 - i * 0.15
        ax.add_patch(Rectangle((0.01, y - 0.045), 0.97, 0.125, transform=ax.transAxes,
                               facecolor="#F4F7FA", edgecolor="#D5DDE7", lw=0.7))
        ax.text(0.04, y + 0.025, f"{pdb}  chain {ch}", transform=ax.transAxes, fontsize=7.4,
                fontweight="bold", color=C_REF)
        ax.text(0.40, y + 0.025, f"{desc} ({uni})", transform=ax.transAxes, fontsize=6.8, color=NAVY)
        ax.text(0.40, y - 0.020, ctx, transform=ax.transAxes, fontsize=6.1, color=GREY)
    ax.text(0.01, 0.11, f"AF3 template-free jobs: {P['af3_template_free']['n_models']} model CIFs → 0 template records", transform=ax.transAxes,
            fontsize=6.8, color=C_MONO, fontweight="bold")
    ax.text(0.01, 0.04, "templates/ directory: absent · msas/ present in both jobs", transform=ax.transAxes,
            fontsize=6.2, color=GREY)

    # ---------------- B  TM contrast
    ax = axes[0, 1]
    afdb_tm = [t for t in P["afdb_tm_align_549_654_vs_1KX5"] if t["chain"] == "C"][0]["tm_norm_model"]
    v = np.array([m["tm"]["H2A_C"]["tm_norm_query"] for m in mono])
    ax.bar(0, afdb_tm, color=C_REF, alpha=0.8, width=0.6)
    ax.bar(1, v.mean(), color=C_MONO, alpha=0.8, width=0.6)
    ax.scatter(1 + rng.uniform(-0.12, 0.12, 5), v, s=24, color="#222222", zorder=4)
    ax.text(0, afdb_tm + 0.006, f"{afdb_tm:.3f}", ha="center", fontsize=7.2, color=C_REF)
    ax.text(1, v.mean() + 0.006, f"{v.min():.3f}–{v.max():.3f}", ha="center", fontsize=7.0, color=C_MONO)
    ax.text(0.02, 0.92, f"Δ vs AFDB: m0 {v[0] - afdb_tm:+.3f}\nrange {v.min() - afdb_tm:+.3f} to {v.max() - afdb_tm:+.3f}",
            transform=ax.transAxes, fontsize=6.4, color=C_REF, va="top")
    ax.set_xlim(-0.55, 1.55)
    ax.set_ylim(0.70, 0.86)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["AFDB v6 549–654\n(template-based, 4 H2A)", "AF3 MONO\n(template-free)"], fontsize=6.6)
    style(ax, "B  H2A TM vs 1KX5 chain C: template removal", "TM-score (query norm.)", (0.70, 0.86))
    ax.text(0.02, 0.035, "fold persists without any H2A template; AFDB similarity was circular",
            transform=ax.transAxes, fontsize=6.0, color="#333333")

    # ---------------- C  gene30 domain architecture
    ax = axes[0, 2]
    L = P["contig"]["gene30"]["aa_length"]
    ax.set_xlim(0, L + 10)
    ax.set_ylim(0, 4.6)
    ax.set_yticks([3.3, 1.7, 0.45])
    ax.set_yticklabels(["gene30\n(686 aa)", "PF13699\neCIS_core", "PF00125\nHistone"], fontsize=6.5)
    ax.add_patch(Rectangle((1, 3.0), L - 2, 0.6, facecolor="#DCE3EC", edgecolor=NAVY, lw=0.8))
    ax.add_patch(Rectangle((1, 3.0), 199, 0.6, facecolor="#9fc3e0", edgecolor="none"))
    ax.text(100, 3.30, "N-term\n200 aa", ha="center", va="center", fontsize=5.6, color=NAVY)
    ax.add_patch(Rectangle((549, 3.0), 106, 0.6, facecolor=C_MONO, edgecolor=NAVY, lw=0.8))
    ax.text(602, 3.85, "H2A core 549–654 → AF3", ha="center", fontsize=6.0, color=C_MONO, fontweight="bold")
    ax.add_patch(Rectangle((72, 1.55), 67, 0.30, facecolor=C_S, edgecolor="none"))
    ax.text(72, 2.02, "PF13699 73–138 (36.3 ≥ 22.0)", fontsize=5.9, color="#8a5a12")
    ax.add_patch(Rectangle((593, 0.30), 70, 0.30, facecolor=C_MONO, edgecolor="none"))
    ax.text(593, 0.78, "PF00125 594–662 (32.1 ≥ 26.4)", fontsize=5.9, color=C_MONO)
    ax.set_xlabel("gene30 residue (1–686; contig CFAFJS010000015.1, + strand)", fontsize=7.2)
    style(ax, "C  Sediment cargo gene30 domain architecture", None)
    ax.text(0.02, 0.04, "N-term 200 aa identity vs gene29 63.6% · gene31 58.8% · GC3 0.3115",
            transform=ax.transAxes, fontsize=5.8, color="#333333")

    # ---------------- D  contig locus (one row per gene, position bar)
    ax = axes[1, 0]
    clen = P["contig"]["length_bp"]
    genes = [("gene21", 27782, 31924, "tape measure (PF19268)", C_A),
             ("gene18", 20819, 21244, "gp25 (PF04965)", C_A),
             ("gene16", 18715, 20511, "baseplate V (PF04717)", C_A),
             ("gene15", 18038, 18718, "tube (PF19266)", C_A),
             ("gene07", 8810, 12424, "AAA+ ATPase (PF00004)", C_A),
             ("gene31", 43879, 46566, "cargo 3 · PF13699", C_S),
             ("gene30", 41761, 43821, "cargo 2 · PF13699 + PF00125", C_MONO),
             ("gene29", 39631, 41685, "cargo 1 · PF13699", C_S)]
    ys = np.arange(len(genes))[::-1]
    for y, (g, s, e, lab, col) in zip(ys, genes):
        ax.barh(y, e - s, left=s, height=0.62, color=col, alpha=0.85)
        ax.text(e + 500, y, f"{s:,}–{e:,}", va="center", fontsize=5.5, color=GREY)
    ax.set_yticks(ys)
    ax.set_yticklabels([f"{g}  {lab}" for g, _, _, lab, _ in genes], fontsize=5.9)
    ax.set_ylim(-1.3, 7.7)
    ax.set_xlim(0, clen + 7800)
    ax.set_xticks(np.arange(0, 55000, 10000))
    ax.set_xticklabels([f"{x // 1000}k" for x in np.arange(0, 55000, 10000)], fontsize=6.4)
    ax.set_xlabel("contig position (bp; 52,488 bp, GCA_983167995.1, PRJEB73266)", fontsize=7.0)
    style(ax, "D  Sediment contig locus (52,488 bp)", None)
    ax.grid(axis="x", alpha=0.16)
    ax.text(1, -0.8, "35 Pyrodigal ORFs, all + strand · cargo PF13699 bits 36.1 / 36.3 / 36.3",
            fontsize=5.8, color="#333333", va="center")

    # ---------------- E  AFDB pLDDT profile
    ax = axes[1, 1]
    conf = json.load(open(os.path.join(rroot, "data", "AF-A0A1I2WKQ9-F1-confidence_v6.json"), encoding="utf-8"))
    rn = np.array(conf["residueNumber"])
    sc = np.array(conf["confidenceScore"])
    ax.fill_between(rn, 20, sc, color="#cfe0ef", lw=0)
    ax.plot(rn, sc, color=C_A, lw=0.8)
    ax.axvspan(549, 654, color=C_MONO, alpha=0.20, lw=0)
    ax.axhline(70, color=GREY, ls=":", lw=0.8)
    ax.axhline(90, color=GREY, ls="--", lw=0.8)
    ax.text(0.03, 0.95, "1–548 mean 45.99", transform=ax.transAxes, fontsize=6.4, color=GREY, va="top")
    ax.text(0.97, 0.95, "549–654 mean 79.21\n(H2A core, 106 aa)", transform=ax.transAxes, fontsize=6.4,
            color=C_MONO, va="top", ha="right", fontweight="bold")
    ax.set_xlabel("AFDB v6 residue (A0A1I2WKQ9, 654 aa)", fontsize=7.2)
    style(ax, "E  AFDB v6 pLDDT profile (1–654)", "pLDDT", (20, 100))
    ax.set_xlim(1, 654)

    # ---------------- F  sequence identity to histones
    ax = axes[1, 2]
    ident = P["core_vs_histones_identity_local"]
    names = [("P06897_XenH2A", "Xen H2A"), ("P04908_HsH2A", "Human H2A"),
             ("P0C0S5_HsH2AZ", "H2A.Z"), ("P33778_HsH2B", "H2B"),
             ("P68431_HsH3", "H3"), ("P62805_HsH4", "H4"),
             ("P48781_HMf1", "HMf-1")]
    cols = [C_MONO, C_MONO, C_MONO, C_A, C_B, C_S, C_REF]
    for i, (k, lab) in enumerate(names):
        val = ident[k]["identity_pct"]
        ax.bar(i, val, color=cols[i], alpha=0.8, width=0.64)
        ax.text(i, val + 1.2, f"{val:.1f}%", ha="center", fontsize=5.9, color="#333333")
    ax.set_xticks(range(len(names)))
    ax.set_xticklabels([n[1] for n in names], fontsize=6.0, rotation=28, ha="right")
    ax.set_ylim(0, 78)
    style(ax, "F  H2A core identity vs histones (106 aa)", "identity (%)", (0, 78))
    ax.text(0.02, 0.95, "PF00125 27.8 (≥26.4) · PF00808 no hit · PF16211 no hit", transform=ax.transAxes,
            fontsize=5.8, color="#333333", va="top")

    fig.suptitle("Figure 4 · AFDB v6 template circularity and sediment-locus architecture of Claude Conjecture #270\n"
                 "AFDB 549–654 used four H2A/macroH2A templates (1ID3 C, 1U35 G, 5Z23 C, 2F8N G); the template-free AF3 jobs used none",
                 fontsize=9.8, fontweight="bold", x=0.01, ha="left", y=0.995)
    fig.text(0.01, 0.006,
             "Panel A/B: AFDB model AF-A0A1I2WKQ9-F1 v6 (654 aa; UniProt entry Inactive/DELETED; RefSeq WP_090445769.1 active, 100% identical). Panel C/D: sediment contig CFAFJS010000015.1 (52,488 bp; GCA_983167995.1, PRJEB73266), Pyrodigal 3.7.1 meta.\n"
             "Panel E: AFDB v6 per-residue pLDDT (global 51.38; 549–654 mean 79.21). Panel F: BLOSUM62 local alignment of the 106-aa core vs histone sequences; HMM scores vs Pfam gathering cutoffs.\n"
             "Sources: scripts/00_verify_phase1.py → results/phase1_verification.json; AlphaFold DB (CC BY 4.0) and NCBI public records.",
             fontsize=6.3, color="#555555")
    fig.tight_layout(rect=[0, 0.048, 1, 0.945])
    fig.savefig(os.path.join(FIG, "fig4_template_circularity_and_locus.png"), dpi=300)
    fig.savefig(os.path.join(FIG, "fig4_template_circularity_and_locus.pdf"))
    print("wrote", os.path.join(FIG, "fig4_template_circularity_and_locus.png"))


if __name__ == "__main__":
    main()
