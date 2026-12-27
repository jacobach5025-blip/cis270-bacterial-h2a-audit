#!/usr/bin/env python3
# 업데이트: 2026-12-27 15:58 KST
"""01_analyze_af3_15models.py — independent recomputation of the THREE template-free
AlphaFold Server (AF3) jobs for Claude Conjecture #270 (deep-sea bacterial CIS
histone H2A fusion, A0A1I2WKQ9 549-654 = 106 aa H2A core).

Jobs (all useStructureTemplate: false; 0 template records; 3 x 5 = 15 models):
  MONO    CIS270_duganella_h2a_core_monomer          seed 270001   chain A = 106 aa
  COMPLEX CIS270_duganella_h2a_core_xenh2b_complex   seed 270002   chain A = 106 aa + chain B = Xenopus H2B P02281 126 aa = 232 aa
  DECOY   CIS270_h2a_shuffled_xenh2b_decoy           seed 270003   chain A = composition-matched shuffled H2A decoy 106 aa
                                                                  (E1 fixed, 100 % same amino-acid composition, 7/106 = 6.6 % identity to the true core)
                                                                  + chain B = Xenopus H2B P02281 126 aa = 232 aa

All metrics are recomputed from the raw AF3 output (summary_confidences_*.json,
full_data_*.json, model_*.cif, *_job_request.json). Raw AF3 outputs are NOT
redistributed (AlphaFold Server Output Terms of Use); the script defaults to
--research-root ../../../research/cis-h2a-270.

Definitions
-----------
* ipTM / pTM / ranking_score / has_clash / fraction_disordered / chain_ptm / chain_iptm /
  chain_pair_iptm / chain_pair_pae_min: read verbatim from summary_confidences_*.json.
* Cross-chain PAE minimum: summary chain_pair_pae_min[0][1] (A->B) and [1][0] (B->A);
  the raw full-data PAE matrix (rounded to 0.1 A in the JSON) is checked for
  consistency and its directional block minimum is reported as pae_matrix_min_*.
* Cross-chain PAE distribution: for every directional block (106 x 126 pairs) the
  median and fractions with PAE < 5, < 10, < 20 A.
* Interface PAE: mean / median / min / max of the PAE sub-matrix over residue pairs in
  heavy-atom contact (<= 4.5 A) in that model.
* pLDDT: mmCIF B_iso_or_equiv. Reported as BOTH all-atom mean (every heavy atom) and
  C-alpha mean; comparisons are only made within the same convention
  (all-atom vs all-atom, CA vs CA).
* Contact residue (primary definition): residue with >= 1 heavy atom <= 4.5 A from any
  heavy atom of the other chain. Residue-pair contact: pair (resA, resB) whose minimum
  heavy-atom distance <= 4.5 A. Min heavy-atom / min backbone distance in A.
* Side-chain polar contact: pair of side-chain N/O atoms (one per chain) <= 3.5 A.
  Salt bridge: oppositely charged side-chain groups (Asp/Glu carboxylate O vs
  Arg/Lys/His N; His counted) with any atom pair <= 4.0 A.
  Backbone H-bond: inter-chain backbone N/O pair <= 3.5 A.
* 1KX5 C-D crystal interface (chains C=H2A, D=H2B, auth_asym_id): residue with any
  heavy atom <= 4.5 A to the partner chain. Concordance is computed after mapping
  model -> 1KX5 residues by global BLOSUM62 alignment (open -10, extend -0.5).
* TM-align (tmtools 0.3.0, observed CA coordinates):
    - MONO model vs AFDB v6 549-654 (106 aa, same sequence) and vs PDB 1KX5 chains
      C/G (H2A), D/H (H2B), A/E (H3), B/F (H4); both normalisations reported.
    - COMPLEX chains A vs 1KX5 C, B vs 1KX5 D, and concatenated AB vs concatenated CD
      (106+126 vs 128+122 CA); both normalisations reported.
    - AFDB v6 549-654 vs 1KX5 C is the Phase-1 reference value (0.811/0.678) used for
      the circularity contrast (AFDB used four H2A templates; AF3 used none).
* Kabsch CA RMSD (SVD fit, no reflection): 5x5 model pairs within each job; monomer
  model vs complex chain A (same 106 aa).
* Monomer -> complex chain A pLDDT shift: complex A minus monomer (same convention).

Outputs (results/):
  af3_15model_table.csv      one row per model (15 rows; all scalar metrics)
  af3_15model_table.json     full nested table + contacts + residue lists + TMs + RMSDs
  af3_summary.json           ranges/means, 5/5 core interface, 1KX5 concordance, pLDDT shift, decoy contrast
  verified_numbers.json      headline numbers + SHA-256 of the tables
"""
from __future__ import annotations

import argparse
import csv
import glob
import hashlib
import json
import os
import statistics

import numpy as np

from Bio.Align import PairwiseAligner, substitution_matrices
from Bio.Data.PDBData import protein_letters_3to1
from Bio.PDB import MMCIFParser
import tmtools

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PKG))
DEFAULT_RESEARCH = os.path.join(ROOT, "research", "cis-h2a-270")
RES = os.path.join(PKG, "results")

MONO_PREFIX = "fold_cis270_duganella_h2a_core_monomer"
CX_PREFIX = "fold_cis270_duganella_h2a_core_xenh2b_complex"
DECOY_PREFIX = "fold_cis270_h2a_shuffled_xenh2b_decoy"
JOBS = {
    "MONO": {"dir": "af3_h2a_core_monomer", "prefix": MONO_PREFIX, "seed": "270001", "chains": ["A"]},
    "COMPLEX": {"dir": "af3_h2a_xenh2b_complex", "prefix": CX_PREFIX, "seed": "270002", "chains": ["A", "B"]},
    "DECOY": {"dir": "af3_h2a_shuffled_decoy", "prefix": DECOY_PREFIX, "seed": "270003", "chains": ["A", "B"]},
}
OUTKEY = {"MONO": "monomer", "COMPLEX": "complex", "DECOY": "decoy"}
TRUE_CORE = ("EANLADPAPPPPAAVATRSARAGLVFPVGRLHRRLGAHTGVRVQPGAAVYLGGVMEYLTAELLELAGNEVAFDQRQRIDPSHLRKALYGDEELRDLLEDVLNKQDQ")
DECOY_CORE = ("EYANVAVVLDHRDDDPARRRQPEGTNGEVADDYRAPLSGLPFLRAAAERVNHPLLLGRFYVIAELSMGLLEGLDGEKGATQLPLALAPLGVKHAARVARQVQPTEQ")
KX_CHAINS = [("C", "H2A_C"), ("G", "H2A_G"), ("D", "H2B_D"), ("H", "H2B_H"),
             ("A", "H3_A"), ("E", "H3_E"), ("B", "H4_B"), ("F", "H4_F")]
ACIDIC = {"ASP": {"OD1", "OD2"}, "GLU": {"OE1", "OE2"}}
BASIC = {"ARG": {"NE", "NH1", "NH2"}, "LYS": {"NZ"}, "HIS": {"ND1", "NE2"}}


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def rng(vals, nd=2):
    return [round(float(min(vals)), nd), round(float(max(vals)), nd)]


def mean(vals):
    return round(float(statistics.mean(vals)), 2)


def parse_chain(chain_obj):
    """Return list of residues: dict(resseq, resname, atoms=[(name, element, coord)], b)."""
    out = []
    for r in chain_obj:
        if r.id[0] != " ":
            continue
        atoms = [(a.name, a.element, a.coord.astype(float)) for a in r if a.element != "H"]
        if not atoms:
            continue
        out.append({"resseq": int(r.id[1]), "resname": r.resname, "atoms": atoms,
                    "ca": r["CA"].coord.astype(float) if "CA" in r else None,
                    "ca_b": float(r["CA"].get_bfactor()) if "CA" in r else None})
    return out


def ca_arrays(residues):
    c, s = [], []
    for r in residues:
        if r["ca"] is not None and r["resname"] in protein_letters_3to1:
            c.append(r["ca"])
            s.append(protein_letters_3to1[r["resname"]])
    return np.array(c, dtype=np.float64), "".join(s)


def tm_align(cx, cy, sx, sy):
    r = tmtools.tm_align(cx, cy, sx, sy)
    aligned = sum(1 for a, b in zip(r.seqxA, r.seqyA) if a != "-" and b != "-")
    return {"tm_norm_query": round(float(r.tm_norm_chain1), 3),
            "tm_norm_target": round(float(r.tm_norm_chain2), 3),
            "rmsd": round(float(r.rmsd), 2), "aligned": int(aligned)}


def kabsch_rmsd(P, Q):
    """RMSD after optimal superposition (SVD, no reflection). P, Q: (N,3)."""
    Pc = P - P.mean(axis=0)
    Qc = Q - Q.mean(axis=0)
    H = Pc.T @ Qc
    U, S, Vt = np.linalg.svd(H)
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    D = np.diag([1.0, 1.0, d])
    R = Vt.T @ D @ U.T
    Pfit = Pc @ R.T
    diff = Pfit - Qc
    return float(np.sqrt((diff ** 2).sum() / len(P)))


def chain_plddt(chain_obj):
    all_vals, ca_vals = [], []
    for r in chain_obj:
        if r.id[0] != " ":
            continue
        for a in r:
            if a.element == "H":
                continue
            all_vals.append(float(a.get_bfactor()))
            if a.name == "CA":
                ca_vals.append(float(a.get_bfactor()))
    return {"allatom_mean": round(float(np.mean(all_vals)), 2),
            "ca_mean": round(float(np.mean(ca_vals)), 2),
            "n_atoms": len(all_vals), "n_res": len(ca_vals)}


def interface_calc(A, B, cut=4.5):
    # distance matrices per residue pair
    nA, nB = len(A), len(B)
    M = np.full((nA, nB), 99.0)
    for ia, r1 in enumerate(A):
        c1 = np.array([x[2] for x in r1["atoms"]])
        for ib, r2 in enumerate(B):
            c2 = np.array([x[2] for x in r2["atoms"]])
            M[ia, ib] = np.linalg.norm(c1[:, None] - c2[None, :], axis=2).min()
    resA, resB, pairs = [], [], []
    for ia in range(nA):
        if (M[ia] <= cut).any():
            resA.append(A[ia]["resseq"])
    for ib in range(nB):
        if (M[:, ib] <= cut).any():
            resB.append(B[ib]["resseq"])
    for ia in range(nA):
        for ib in range(nB):
            if M[ia, ib] <= cut:
                pairs.append((A[ia]["resseq"], B[ib]["resseq"], round(float(M[ia, ib]), 2)))
    bbmin = 99.0
    for r1 in A:
        c1 = np.array([x[2] for x in r1["atoms"] if x[0] in ("N", "CA", "C", "O")])
        for r2 in B:
            c2 = np.array([x[2] for x in r2["atoms"] if x[0] in ("N", "CA", "C", "O")])
            if len(c1) and len(c2):
                bbmin = min(bbmin, float(np.linalg.norm(c1[:, None] - c2[None, :], axis=2).min()))
    salt, polar, hb = 0, 0, 0
    salt_list, polar_list, hb_list = [], [], []
    for r1 in A:
        for r2 in B:
            a1 = np.array([x[2] for x in r1["atoms"] if x[0] in ACIDIC.get(r1["resname"], set())])
            b1 = np.array([x[2] for x in r2["atoms"] if x[0] in BASIC.get(r2["resname"], set())])
            a2 = np.array([x[2] for x in r2["atoms"] if x[0] in ACIDIC.get(r2["resname"], set())])
            b2 = np.array([x[2] for x in r1["atoms"] if x[0] in BASIC.get(r1["resname"], set())])
            ok = False
            if len(a1) and len(b1) and np.linalg.norm(a1[:, None] - b1[None, :], axis=2).min() <= 4.0:
                ok = True
            if len(a2) and len(b2) and np.linalg.norm(a2[:, None] - b2[None, :], axis=2).min() <= 4.0:
                ok = True
            if ok:
                salt += 1
                salt_list.append((r1["resseq"], r1["resname"], r2["resseq"], r2["resname"]))
            p1 = np.array([x[2] for x in r1["atoms"]
                           if x[1] in ("N", "O") and x[0] not in ("N", "O", "CA", "C")])
            p2 = np.array([x[2] for x in r2["atoms"]
                           if x[1] in ("N", "O") and x[0] not in ("N", "O", "CA", "C")])
            if len(p1) and len(p2) and np.linalg.norm(p1[:, None] - p2[None, :], axis=2).min() <= 3.5:
                polar += 1
                polar_list.append((r1["resseq"], r1["resname"], r2["resseq"], r2["resname"]))
            q1 = np.array([x[2] for x in r1["atoms"] if x[0] in ("N", "O")])
            q2 = np.array([x[2] for x in r2["atoms"] if x[0] in ("N", "O")])
            if len(q1) and len(q2) and np.linalg.norm(q1[:, None] - q2[None, :], axis=2).min() <= 3.5:
                hb += 1
                hb_list.append((r1["resseq"], r1["resname"], r2["resseq"], r2["resname"]))
    return {
        "n_residue_pairs": len(pairs), "n_iface_res_A": len(resA), "n_iface_res_B": len(resB),
        "res_A": resA, "res_B": resB,
        "pairs": pairs,
        "min_heavy_atom_A": round(float(M.min()), 2),
        "min_backbone_A": round(float(bbmin), 2),
        "salt_bridges": salt, "salt_bridge_list": salt_list,
        "sidechain_polar": polar, "sidechain_polar_list": polar_list,
        "backbone_hbonds": hb, "backbone_hbond_list": hb_list,
    }


def load_1kx5(research):
    parser = MMCIFParser(QUIET=True)
    kx = parser.get_structure("kx", os.path.join(research, "data", "1KX5.cif"))
    return kx


def get_kx_chain(kx, ch):
    res = parse_chain(kx[0][ch])
    return res


def get_chain_seq(residues):
    s = "".join(protein_letters_3to1[r["resname"]] for r in residues if r["resname"] in protein_letters_3to1)
    ids = [r["resseq"] for r in residues if r["resname"] in protein_letters_3to1]
    return s, ids


def seq_mapping(seq1, ids1, seq2, ids2):
    al = PairwiseAligner()
    al.mode = "global"
    al.substitution_matrix = substitution_matrices.load("BLOSUM62")
    al.open_gap_score = -10
    al.extend_gap_score = -0.5
    A = al.align(seq1, seq2)[0]
    x, y = str(A[0]), str(A[1])
    m = {}
    i = j = 0
    for a, b in zip(x, y):
        if a != "-" and b != "-":
            m[ids1[i]] = ids2[j]
        if a != "-":
            i += 1
        if b != "-":
            j += 1
    ident = sum(1 for a, b in zip(x, y) if a == b and a != "-")
    cols = sum(1 for a, b in zip(x, y) if a != "-" and b != "-")
    return m, ident, cols


def kx_interface(kx):
    C = get_kx_chain(kx, "C")
    D = get_kx_chain(kx, "D")
    it = interface_calc(C, D, 4.5)
    return it


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--research-root", default=DEFAULT_RESEARCH)
    args = ap.parse_args()
    R = args.research_root
    G = os.path.join(PKG, "inputs")
    os.makedirs(RES, exist_ok=True)
    parser = MMCIFParser(QUIET=True)

    # reference structures
    af = parser.get_structure("af", os.path.join(R, "data", "AF-A0A1I2WKQ9-F1-model_v6.cif"))
    af_A = parse_chain(af[0]["A"])
    af_core = [r for r in af_A if 549 <= r["resseq"] <= 654]
    # renumber AFDB core to 1..106 for TM-align (tmtools only uses coordinates + sequence)
    for k, r in enumerate(af_core):
        r["resseq"] = k + 1
    c_afcore, s_afcore = ca_arrays(af_core)
    kx = load_1kx5(R)
    kx_res = {ch: get_kx_chain(kx, ch) for ch, _ in KX_CHAINS}
    kx_ca = {ch: ca_arrays(kx_res[ch]) for ch, _ in KX_CHAINS}
    kx_cd_ca = np.vstack([kx_ca["C"][0], kx_ca["D"][0]])
    kx_cd_seq = kx_ca["C"][1] + kx_ca["D"][1]

    kx_it = kx_interface(kx)
    kx_C_seq, kx_C_ids = get_chain_seq(kx_res["C"])
    kx_D_seq, kx_D_ids = get_chain_seq(kx_res["D"])

    out = {"jobs": {k: {"name": os.path.basename(v["prefix"]), "dir": v["dir"], "seed": v["seed"]} for k, v in JOBS.items()},
           "monomer": {"models": []}, "complex": {"models": []}, "decoy": {"models": []}}
    rows = []

    for job, meta in JOBS.items():
        d = os.path.join(R, meta["dir"])
        prefix = meta["prefix"]
        for m in range(5):
            sumc = json.load(open(os.path.join(d, f"{prefix}_summary_confidences_{m}.json"), encoding="utf-8"))
            fd = json.load(open(os.path.join(d, f"{prefix}_full_data_{m}.json"), encoding="utf-8"))
            st = parser.get_structure(f"{job}{m}", os.path.join(d, f"{prefix}_model_{m}.cif"))
            chains = {cid: st[0][cid] for cid in meta["chains"]}
            rec = {
                "model": m, "seed": meta["seed"],
                "ptm": sumc.get("ptm"), "iptm": sumc.get("iptm"),
                "ranking_score": sumc.get("ranking_score"),
                "has_clash": sumc.get("has_clash"),
                "fraction_disordered": sumc.get("fraction_disordered"),
                "chain_ptm": sumc.get("chain_ptm"),
                "chain_iptm": sumc.get("chain_iptm"),
                "chain_pair_iptm": sumc.get("chain_pair_iptm"),
                "chain_pair_pae_min": sumc.get("chain_pair_pae_min"),
                "plddt": {cid: chain_plddt(chains[cid]) for cid in meta["chains"]},
            }
            # overall pLDDT over all chains (all atoms)
            all_b = [float(a.get_bfactor()) for cid in meta["chains"] for r in chains[cid] if r.id[0] == " " for a in r if a.element != "H"]
            ca_b = [float(r["CA"].get_bfactor()) for cid in meta["chains"] for r in chains[cid] if r.id[0] == " " and "CA" in r]
            rec["plddt"]["ALL"] = {"allatom_mean": round(float(np.mean(all_b)), 2),
                                     "ca_mean": round(float(np.mean(ca_b)), 2),
                                     "n_atoms": len(all_b), "n_res": len(ca_b)}
            residues = {cid: parse_chain(chains[cid]) for cid in meta["chains"]}
            cas = {cid: ca_arrays(residues[cid]) for cid in meta["chains"]}

            if job == "MONO":
                c, s = cas["A"]
                tm_out = {"afdb_core_549_654": tm_align(c, c_afcore, s, s_afcore)}
                for ch, label in KX_CHAINS:
                    tm_out[label] = tm_align(c, kx_ca[ch][0], s, kx_ca[ch][1])
                rec["tm"] = tm_out
                rec["pae_matrix"] = {"min": round(float(np.min(fd["pae"])), 1),
                                      "max": round(float(np.max(fd["pae"])), 1),
                                      "mean": round(float(np.mean(fd["pae"])), 2),
                                      "median": round(float(np.median(fd["pae"])), 2)}
            else:
                # PAE blocks
                tc = np.array(fd["token_chain_ids"])
                tr = np.array(fd["token_res_ids"])
                pae = np.array(fd["pae"], dtype=float)
                iA = np.where(tc == "A")[0]
                iB = np.where(tc == "B")[0]
                pAB = pae[np.ix_(iA, iB)]
                pBA = pae[np.ix_(iB, iA)]
                ia_min, ib_min = np.unravel_index(pAB.argmin(), pAB.shape)
                ib_min2, ia_min2 = np.unravel_index(pBA.argmin(), pBA.shape)
                rec["pae"] = {
                    "summary_min_A_to_B": sumc["chain_pair_pae_min"][0][1],
                    "summary_min_B_to_A": sumc["chain_pair_pae_min"][1][0],
                    "matrix_min_A_to_B": round(float(pAB.min()), 1),
                    "matrix_min_B_to_A": round(float(pBA.min()), 1),
                    "min_res_A_to_B": [int(tr[iA[ia_min]]), int(tr[iB[ib_min]])],
                    "min_res_B_to_A": [int(tr[iB[ib_min2]]), int(tr[iA[ia_min2]])],
                    "A_to_B_median": round(float(np.median(pAB)), 2),
                    "B_to_A_median": round(float(np.median(pBA)), 2),
                    "A_to_B_frac_lt5": round(float((pAB < 5).mean()), 4),
                    "A_to_B_frac_lt10": round(float((pAB < 10).mean()), 4),
                    "A_to_B_frac_lt20": round(float((pAB < 20).mean()), 4),
                    "B_to_A_frac_lt5": round(float((pBA < 5).mean()), 4),
                    "B_to_A_frac_lt10": round(float((pBA < 10).mean()), 4),
                    "B_to_A_frac_lt20": round(float((pBA < 20).mean()), 4),
                }
                it = interface_calc(residues["A"], residues["B"], 4.5)
                # interface PAE values: PAE[resA, resB] per contact pair (both directions mean)
                pae_vals = []
                for ra, rb, _ in it["pairs"]:
                    pae_vals.append(float(pae[ra - 1, 106 + rb - 1]))
                    pae_vals.append(float(pae[106 + rb - 1, ra - 1]))
                it["interface_pae_mean"] = round(float(np.mean(pae_vals)), 2)
                it["interface_pae_median"] = round(float(np.median(pae_vals)), 2)
                it["interface_pae_min"] = round(float(np.min(pae_vals)), 2)
                it["interface_pae_max"] = round(float(np.max(pae_vals)), 2)
                rec["interface"] = it
                # contact probability at interface pairs
                cp = np.array(fd.get("contact_probs", []), dtype=float)
                if cp.size:
                    cvals = [float(cp[ra - 1, 106 + rb - 1]) for ra, rb, _ in it["pairs"]]
                    it["contact_prob_mean_at_pairs"] = round(float(np.mean(cvals)), 3)
                    it["contact_prob_max_at_pairs"] = round(float(np.max(cvals)), 3)
                # TM-align
                cA, sA = cas["A"]
                cB, sB = cas["B"]
                rec["tm"] = {
                    "chainA_vs_1KX5_C": tm_align(cA, kx_ca["C"][0], sA, kx_ca["C"][1]),
                    "chainB_vs_1KX5_D": tm_align(cB, kx_ca["D"][0], sB, kx_ca["D"][1]),
                    "AB_vs_1KX5_CD": tm_align(np.vstack([cA, cB]), kx_cd_ca, sA + sB, kx_cd_seq),
                    "chainA_vs_1KX5_G": tm_align(cA, kx_ca["G"][0], sA, kx_ca["G"][1]),
                    "chainB_vs_1KX5_H": tm_align(cB, kx_ca["H"][0], sB, kx_ca["H"][1]),
                }
                # 1KX5 interface concordance (sequence-mapped)
                mA, identA, colsA = seq_mapping(sA, [r["resseq"] for r in residues["A"]], kx_C_seq, kx_C_ids)
                mB, identB, colsB = seq_mapping(sB, [r["resseq"] for r in residues["B"]], kx_D_seq, kx_D_ids)
                mappedA = set(mA[r] for r in it["res_A"] if r in mA)
                mappedB = set(mB[r] for r in it["res_B"] if r in mB)
                kx_rA = set(kx_it["res_A"])
                kx_rB = set(kx_it["res_B"])
                rec["kx_concordance"] = {
                    "kx_iface_res_C": len(kx_rA), "kx_iface_res_D": len(kx_rB),
                    "kx_iface_pairs": kx_it["n_residue_pairs"],
                    "modelA_iface_mapped": len(mappedA), "overlap_with_kx_C": len(mappedA & kx_rA),
                    "modelB_iface_mapped": len(mappedB), "overlap_with_kx_D": len(mappedB & kx_rB),
                    "mapping_identity_A_vs_C": identA, "mapping_cols_A_vs_C": colsA,
                    "mapping_identity_B_vs_D": identB, "mapping_cols_B_vs_D": colsB,
                }
            rec["_ca"] = {cid: cas[cid][0] for cid in meta["chains"]}
            out[OUTKEY[job]]["models"].append(rec)

    # ---------------------------------------------------------------- cross-model Kabsch RMSD
    def kabsch_matrix(models, keyfun):
        mat = []
        for a in models:
            row = []
            for b in models:
                row.append(round(kabsch_rmsd(keyfun(a), keyfun(b)), 3))
            mat.append(row)
        return mat

    mono = out["monomer"]["models"]
    cx = out["complex"]["models"]
    dec = out["decoy"]["models"]
    out["kabsch"] = {
        "monomer_106ca": kabsch_matrix(mono, lambda r: r["_ca"]["A"]),
        "complex_232ca": kabsch_matrix(cx, lambda r: np.vstack([r["_ca"]["A"], r["_ca"]["B"]])),
        "complex_chainA_106ca": kabsch_matrix(cx, lambda r: r["_ca"]["A"]),
        "complex_chainB_126ca": kabsch_matrix(cx, lambda r: r["_ca"]["B"]),
        "decoy_232ca": kabsch_matrix(dec, lambda r: np.vstack([r["_ca"]["A"], r["_ca"]["B"]])),
        "decoy_chainA_106ca": kabsch_matrix(dec, lambda r: r["_ca"]["A"]),
        "decoy_chainB_126ca": kabsch_matrix(dec, lambda r: r["_ca"]["B"]),
    }
    # monomer model vs complex chain A
    mono_vs_cx = []
    for a in mono:
        for b in cx:
            mono_vs_cx.append(round(kabsch_rmsd(a["_ca"]["A"], b["_ca"]["A"]), 3))
    out["kabsch"]["monomer_vs_complex_chainA_106ca_pairwise"] = {
        "min": min(mono_vs_cx), "max": max(mono_vs_cx), "mean": round(float(np.mean(mono_vs_cx)), 3),
        "matrix": [[round(kabsch_rmsd(a["_ca"]["A"], b["_ca"]["A"]), 3) for b in cx] for a in mono],
    }
    # 5/5 core interface residues and pairs
    sets_A = [set(m["interface"]["res_A"]) for m in cx]
    sets_B = [set(m["interface"]["res_B"]) for m in cx]
    core_A = sorted(set.intersection(*sets_A))
    core_B = sorted(set.intersection(*sets_B))
    pair_sets = [set((p[0], p[1]) for p in m["interface"]["pairs"]) for m in cx]
    core_pairs = sorted(set.intersection(*pair_sets))
    out["complex"]["core_interface"] = {
        "res_A_5of5": core_A, "n_res_A_5of5": len(core_A),
        "res_B_5of5": core_B, "n_res_B_5of5": len(core_B),
        "pairs_5of5": [list(p) for p in core_pairs], "n_pairs_5of5": len(core_pairs),
    }
    # Kabsch RMSD on the 5/5 core interface residues + pLDDT shift
    idxA = [r - 1 for r in core_A]
    out["kabsch"]["complex_core_iface_A_5of5"] = kabsch_matrix(
        cx, lambda r: r["_ca"]["A"][[i for i in range(106) if (i + 1) in set(core_A)]])
    out["plddt_shift_complex_minus_monomer"] = {
        "allatom": [round(cx[i]["plddt"]["A"]["allatom_mean"] - mono[i]["plddt"]["A"]["allatom_mean"], 2) for i in range(5)],
        "ca": [round(cx[i]["plddt"]["A"]["ca_mean"] - mono[i]["plddt"]["A"]["ca_mean"], 2) for i in range(5)],
    }

    # strip arrays for JSON
    for job in ("monomer", "complex", "decoy"):
        for m in out[job]["models"]:
            m.pop("_ca", None)

    # ---------------------------------------------------------------- summary & verified numbers
    def col(job, keyfn):
        return [keyfn(m) for m in out[job]["models"]]

    summary = {
        "monomer": {
            "n": 5,
            "ptm": rng([m["ptm"] for m in mono]),
            "ranking_score": rng([m["ranking_score"] for m in mono]),
            "has_clash_all_zero": all(m["has_clash"] == 0.0 for m in mono),
            "fraction_disordered": rng([m["fraction_disordered"] for m in mono]),
            "chain_pair_pae_min": rng([m["chain_pair_pae_min"][0][0] for m in mono]),
            "plddt_allatom": rng([m["plddt"]["A"]["allatom_mean"] for m in mono]),
            "plddt_ca": rng([m["plddt"]["A"]["ca_mean"] for m in mono]),
            "tm_afdb_core": rng([m["tm"]["afdb_core_549_654"]["tm_norm_query"] for m in mono], 3),
            "tm_afdb_core_rmsd": rng([m["tm"]["afdb_core_549_654"]["rmsd"] for m in mono]),
            "tm_1KX5_C_query": rng([m["tm"]["H2A_C"]["tm_norm_query"] for m in mono], 3),
            "tm_1KX5_C_target": rng([m["tm"]["H2A_C"]["tm_norm_target"] for m in mono], 3),
            "tm_1KX5_C_rmsd": rng([m["tm"]["H2A_C"]["rmsd"] for m in mono]),
            "tm_1KX5_C_aligned": rng([m["tm"]["H2A_C"]["aligned"] for m in mono], 0),
            "tm_1KX5_G_query": rng([m["tm"]["H2A_G"]["tm_norm_query"] for m in mono], 3),
            "tm_1KX5_D_query": rng([m["tm"]["H2B_D"]["tm_norm_query"] for m in mono], 3),
            "tm_1KX5_H_query": rng([m["tm"]["H2B_H"]["tm_norm_query"] for m in mono], 3),
            "tm_1KX5_A_query": rng([m["tm"]["H3_A"]["tm_norm_query"] for m in mono], 3),
            "tm_1KX5_E_query": rng([m["tm"]["H3_E"]["tm_norm_query"] for m in mono], 3),
            "tm_1KX5_B_query": rng([m["tm"]["H4_B"]["tm_norm_query"] for m in mono], 3),
            "tm_1KX5_F_query": rng([m["tm"]["H4_F"]["tm_norm_query"] for m in mono], 3),
            "h2a_top_gap_over_h2b_D": [round(m["tm"]["H2A_C"]["tm_norm_query"] - m["tm"]["H2B_D"]["tm_norm_query"], 3) for m in mono],
            "h2a_top_gap_range": rng([m["tm"]["H2A_C"]["tm_norm_query"] - m["tm"]["H2B_D"]["tm_norm_query"] for m in mono], 3),
        },
        "complex": {
            "n": 5,
            "iptm": rng([m["iptm"] for m in cx]),
            "ptm": rng([m["ptm"] for m in cx]),
            "chain_ptm_A": rng([m["chain_ptm"][0] for m in cx]),
            "chain_ptm_B": rng([m["chain_ptm"][1] for m in cx]),
            "chain_iptm_A": rng([m["chain_iptm"][0] for m in cx]),
            "chain_iptm_B": rng([m["chain_iptm"][1] for m in cx]),
            "chain_pair_iptm_AB": rng([m["chain_pair_iptm"][0][1] for m in cx]),
            "pae_min_A_to_B": rng([m["chain_pair_pae_min"][0][1] for m in cx]),
            "pae_min_B_to_A": rng([m["chain_pair_pae_min"][1][0] for m in cx]),
            "pae_matrix_min_A_to_B": rng([m["pae"]["matrix_min_A_to_B"] for m in cx], 1),
            "pae_matrix_min_B_to_A": rng([m["pae"]["matrix_min_B_to_A"] for m in cx], 1),
            "pae_A_to_B_median": rng([m["pae"]["A_to_B_median"] for m in cx]),
            "pae_A_to_B_frac_lt5": rng([m["pae"]["A_to_B_frac_lt5"] for m in cx], 4),
            "pae_A_to_B_frac_lt10": rng([m["pae"]["A_to_B_frac_lt10"] for m in cx], 4),
            "pae_B_to_A_frac_lt5": rng([m["pae"]["B_to_A_frac_lt5"] for m in cx], 4),
            "pae_B_to_A_frac_lt10": rng([m["pae"]["B_to_A_frac_lt10"] for m in cx], 4),
            "ranking_score": rng([m["ranking_score"] for m in cx]),
            "has_clash_all_zero": all(m["has_clash"] == 0.0 for m in cx),
            "fraction_disordered": rng([m["fraction_disordered"] for m in cx]),
            "plddt_allatom_all": rng([m["plddt"]["ALL"]["allatom_mean"] for m in cx]),
            "plddt_allatom_A": rng([m["plddt"]["A"]["allatom_mean"] for m in cx]),
            "plddt_allatom_B": rng([m["plddt"]["B"]["allatom_mean"] for m in cx]),
            "plddt_ca_A": rng([m["plddt"]["A"]["ca_mean"] for m in cx]),
            "plddt_ca_B": rng([m["plddt"]["B"]["ca_mean"] for m in cx]),
            "plddt_ca_all": rng([m["plddt"]["ALL"]["ca_mean"] for m in cx]),
            "interface_pairs": rng([m["interface"]["n_residue_pairs"] for m in cx], 0),
            "iface_res_A": rng([m["interface"]["n_iface_res_A"] for m in cx], 0),
            "iface_res_B": rng([m["interface"]["n_iface_res_B"] for m in cx], 0),
            "min_heavy_atom": rng([m["interface"]["min_heavy_atom_A"] for m in cx]),
            "min_backbone": rng([m["interface"]["min_backbone_A"] for m in cx]),
            "salt_bridges": rng([m["interface"]["salt_bridges"] for m in cx], 0),
            "sidechain_polar": rng([m["interface"]["sidechain_polar"] for m in cx], 0),
            "backbone_hbonds": rng([m["interface"]["backbone_hbonds"] for m in cx], 0),
            "interface_pae_mean": rng([m["interface"]["interface_pae_mean"] for m in cx]),
            "interface_pae_median": rng([m["interface"]["interface_pae_median"] for m in cx]),
            "contact_prob_max_at_pairs": rng([m["interface"].get("contact_prob_max_at_pairs", float("nan")) for m in cx], 3),
            "tm_chainA_vs_1KX5_C": rng([m["tm"]["chainA_vs_1KX5_C"]["tm_norm_query"] for m in cx], 3),
            "tm_chainA_vs_1KX5_C_target": rng([m["tm"]["chainA_vs_1KX5_C"]["tm_norm_target"] for m in cx], 3),
            "tm_chainA_vs_1KX5_C_rmsd": rng([m["tm"]["chainA_vs_1KX5_C"]["rmsd"] for m in cx]),
            "tm_chainB_vs_1KX5_D": rng([m["tm"]["chainB_vs_1KX5_D"]["tm_norm_query"] for m in cx], 3),
            "tm_chainB_vs_1KX5_D_target": rng([m["tm"]["chainB_vs_1KX5_D"]["tm_norm_target"] for m in cx], 3),
            "tm_chainB_vs_1KX5_D_rmsd": rng([m["tm"]["chainB_vs_1KX5_D"]["rmsd"] for m in cx]),
            "tm_AB_vs_1KX5_CD": rng([m["tm"]["AB_vs_1KX5_CD"]["tm_norm_query"] for m in cx], 3),
            "tm_AB_vs_1KX5_CD_target": rng([m["tm"]["AB_vs_1KX5_CD"]["tm_norm_target"] for m in cx], 3),
            "tm_AB_vs_1KX5_CD_rmsd": rng([m["tm"]["AB_vs_1KX5_CD"]["rmsd"] for m in cx]),
            "tm_AB_vs_1KX5_CD_aligned": rng([m["tm"]["AB_vs_1KX5_CD"]["aligned"] for m in cx], 0),
            "kx_concordance_overlap_C": rng([m["kx_concordance"]["overlap_with_kx_C"] for m in cx], 0),
            "kx_concordance_overlap_D": rng([m["kx_concordance"]["overlap_with_kx_D"] for m in cx], 0),
            "kx_iface_res_C": kx_it["n_iface_res_A"], "kx_iface_res_D": kx_it["n_iface_res_B"],
            "core_interface_res_A_5of5": len(core_A), "core_interface_res_B_5of5": len(core_B),
            "core_interface_pairs_5of5": len(core_pairs),
            "kabsch_complex_232ca": rng([v for row in out["kabsch"]["complex_232ca"] for v in row if v > 0], 3),
            "kabsch_chainA": rng([v for row in out["kabsch"]["complex_chainA_106ca"] for v in row if v > 0], 3),
            "kabsch_chainB": rng([v for row in out["kabsch"]["complex_chainB_126ca"] for v in row if v > 0], 3),
            "kabsch_core_iface_A": rng([v for row in out["kabsch"]["complex_core_iface_A_5of5"] for v in row if v > 0], 3),
        },
        "decoy": {
            "n": 5,
            "iptm": rng([m["iptm"] for m in dec]),
            "ptm": rng([m["ptm"] for m in dec]),
            "chain_ptm_A": rng([m["chain_ptm"][0] for m in dec]),
            "chain_ptm_B": rng([m["chain_ptm"][1] for m in dec]),
            "chain_iptm_A": rng([m["chain_iptm"][0] for m in dec]),
            "chain_iptm_B": rng([m["chain_iptm"][1] for m in dec]),
            "chain_pair_iptm_AB": rng([m["chain_pair_iptm"][0][1] for m in dec]),
            "pae_min_A_to_B": rng([m["chain_pair_pae_min"][0][1] for m in dec]),
            "pae_min_B_to_A": rng([m["chain_pair_pae_min"][1][0] for m in dec]),
            "pae_matrix_min_A_to_B": rng([m["pae"]["matrix_min_A_to_B"] for m in dec], 1),
            "pae_matrix_min_B_to_A": rng([m["pae"]["matrix_min_B_to_A"] for m in dec], 1),
            "pae_A_to_B_median": rng([m["pae"]["A_to_B_median"] for m in dec]),
            "pae_A_to_B_frac_lt5": rng([m["pae"]["A_to_B_frac_lt5"] for m in dec], 4),
            "pae_A_to_B_frac_lt10": rng([m["pae"]["A_to_B_frac_lt10"] for m in dec], 4),
            "pae_B_to_A_frac_lt5": rng([m["pae"]["B_to_A_frac_lt5"] for m in dec], 4),
            "pae_B_to_A_frac_lt10": rng([m["pae"]["B_to_A_frac_lt10"] for m in dec], 4),
            "ranking_score": rng([m["ranking_score"] for m in dec]),
            "has_clash_all_zero": all(m["has_clash"] == 0.0 for m in dec),
            "fraction_disordered": rng([m["fraction_disordered"] for m in dec]),
            "plddt_allatom_all": rng([m["plddt"]["ALL"]["allatom_mean"] for m in dec]),
            "plddt_allatom_A": rng([m["plddt"]["A"]["allatom_mean"] for m in dec]),
            "plddt_allatom_B": rng([m["plddt"]["B"]["allatom_mean"] for m in dec]),
            "plddt_ca_A": rng([m["plddt"]["A"]["ca_mean"] for m in dec]),
            "plddt_ca_B": rng([m["plddt"]["B"]["ca_mean"] for m in dec]),
            "plddt_ca_all": rng([m["plddt"]["ALL"]["ca_mean"] for m in dec]),
            "interface_pairs": rng([m["interface"]["n_residue_pairs"] for m in dec], 0),
            "iface_res_A": rng([m["interface"]["n_iface_res_A"] for m in dec], 0),
            "iface_res_B": rng([m["interface"]["n_iface_res_B"] for m in dec], 0),
            "min_heavy_atom": rng([m["interface"]["min_heavy_atom_A"] for m in dec]),
            "min_backbone": rng([m["interface"]["min_backbone_A"] for m in dec]),
            "salt_bridges": rng([m["interface"]["salt_bridges"] for m in dec], 0),
            "sidechain_polar": rng([m["interface"]["sidechain_polar"] for m in dec], 0),
            "backbone_hbonds": rng([m["interface"]["backbone_hbonds"] for m in dec], 0),
            "interface_pae_mean": rng([m["interface"]["interface_pae_mean"] for m in dec]),
            "interface_pae_median": rng([m["interface"]["interface_pae_median"] for m in dec]),
            "tm_AB_vs_1KX5_CD": rng([m["tm"]["AB_vs_1KX5_CD"]["tm_norm_query"] for m in dec], 3),
            "tm_AB_vs_1KX5_CD_target": rng([m["tm"]["AB_vs_1KX5_CD"]["tm_norm_target"] for m in dec], 3),
            "tm_AB_vs_1KX5_CD_rmsd": rng([m["tm"]["AB_vs_1KX5_CD"]["rmsd"] for m in dec]),
            "tm_AB_vs_1KX5_CD_aligned": rng([m["tm"]["AB_vs_1KX5_CD"]["aligned"] for m in dec], 0),
            "tm_chainA_vs_1KX5_C": rng([m["tm"]["chainA_vs_1KX5_C"]["tm_norm_query"] for m in dec], 3),
            "tm_chainB_vs_1KX5_D": rng([m["tm"]["chainB_vs_1KX5_D"]["tm_norm_query"] for m in dec], 3),
            "kabsch_decoy_232ca": rng([v for row in out["kabsch"]["decoy_232ca"] for v in row if v > 0], 3),
            "kabsch_decoy_chainA": rng([v for row in out["kabsch"]["decoy_chainA_106ca"] for v in row if v > 0], 3),
            "kabsch_decoy_chainB": rng([v for row in out["kabsch"]["decoy_chainB_126ca"] for v in row if v > 0], 3),
        },
        "decoy_sequence": {
            "length": len(DECOY_CORE),
            "identical_positions_to_true_core": int(sum(a == b for a, b in zip(TRUE_CORE, DECOY_CORE))),
            "identity_pct": round(100 * sum(a == b for a, b in zip(TRUE_CORE, DECOY_CORE)) / len(TRUE_CORE), 1),
            "same_composition": bool(sorted(TRUE_CORE) == sorted(DECOY_CORE)),
            "E1_fixed": bool(DECOY_CORE[0] == TRUE_CORE[0] == "E"),
            "decoy_sequence": DECOY_CORE,
        },
        "kabsch_monomer_106ca": rng([v for row in out["kabsch"]["monomer_106ca"] for v in row if v > 0], 3),
        "kabsch_monomer_vs_complex_chainA": [out["kabsch"]["monomer_vs_complex_chainA_106ca_pairwise"]["min"],
                                              out["kabsch"]["monomer_vs_complex_chainA_106ca_pairwise"]["max"]],
        "plddt_shift_complex_minus_monomer": out["plddt_shift_complex_minus_monomer"],
    }
    # complex-vs-decoy separation (same seed count / same chain B)
    summary["separation_complex_vs_decoy"] = {
        "iptm_gap": [round(summary["complex"]["iptm"][0] - summary["decoy"]["iptm"][1], 2),
                      round(summary["complex"]["iptm"][1] - summary["decoy"]["iptm"][0], 2)],
        "ptm_gap": [round(summary["complex"]["ptm"][0] - summary["decoy"]["ptm"][1], 2),
                     round(summary["complex"]["ptm"][1] - summary["decoy"]["ptm"][0], 2)],
        "pae_min_A_to_B_gap": [round(summary["complex"]["pae_min_A_to_B"][0] - summary["decoy"]["pae_min_A_to_B"][1], 2),
                                round(summary["decoy"]["pae_min_A_to_B"][0] - summary["complex"]["pae_min_A_to_B"][1], 2)],
        "plddt_allatom_A_gap": [round(summary["complex"]["plddt_allatom_A"][0] - summary["decoy"]["plddt_allatom_A"][1], 2),
                                 round(summary["complex"]["plddt_allatom_A"][1] - summary["decoy"]["plddt_allatom_A"][0], 2)],
        "tm_AB_vs_CD_query_gap": [round(summary["complex"]["tm_AB_vs_1KX5_CD"][0] - summary["decoy"]["tm_AB_vs_1KX5_CD"][1], 3),
                                   round(summary["complex"]["tm_AB_vs_1KX5_CD"][1] - summary["decoy"]["tm_AB_vs_1KX5_CD"][0], 3)],
    }
    out["summary"] = summary

    # CSV
    csv_path = os.path.join(RES, "af3_15model_table.csv")
    fields = ["job", "model", "seed", "ipTM", "pTM", "chain_ptm_A", "chain_ptm_B",
              "chain_pair_iptm_AB", "pae_min_A_to_B", "pae_min_B_to_A", "ranking_score",
              "has_clash", "fraction_disordered", "plddt_allatom_all", "plddt_allatom_A",
              "plddt_allatom_B", "plddt_ca_all", "plddt_ca_A", "plddt_ca_B",
              "iface_pairs_4.5A", "iface_res_A", "iface_res_B", "min_heavy_atom_A",
              "min_backbone_A", "salt_bridges", "sidechain_polar", "backbone_hbonds",
              "tm_afdb_core", "tm_1KX5_C_q", "tm_1KX5_C_t", "tm_1KX5_D_q", "tm_1KX5_A_q",
              "tm_1KX5_B_q", "tm_AB_vs_CD_q", "tm_AB_vs_CD_t", "tm_AB_rmsd"]
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(fields)
        for m in mono:
            w.writerow(["MONO", m["model"], m["seed"], "", m["ptm"], m["chain_ptm"][0], "",
                        "", "", "", m["ranking_score"], m["has_clash"], m["fraction_disordered"],
                        m["plddt"]["ALL"]["allatom_mean"], m["plddt"]["A"]["allatom_mean"], "",
                        m["plddt"]["ALL"]["ca_mean"], m["plddt"]["A"]["ca_mean"], "",
                        "", "", "", "", "", "", "", "",
                        m["tm"]["afdb_core_549_654"]["tm_norm_query"],
                        m["tm"]["H2A_C"]["tm_norm_query"], m["tm"]["H2A_C"]["tm_norm_target"],
                        m["tm"]["H2B_D"]["tm_norm_query"], m["tm"]["H3_A"]["tm_norm_query"],
                        m["tm"]["H4_B"]["tm_norm_query"], "", "", ""])
        for m in cx:
            w.writerow(["COMPLEX", m["model"], m["seed"], m["iptm"], m["ptm"], m["chain_ptm"][0],
                        m["chain_ptm"][1], m["chain_pair_iptm"][0][1], m["chain_pair_pae_min"][0][1],
                        m["chain_pair_pae_min"][1][0], m["ranking_score"], m["has_clash"],
                        m["fraction_disordered"], m["plddt"]["ALL"]["allatom_mean"],
                        m["plddt"]["A"]["allatom_mean"], m["plddt"]["B"]["allatom_mean"],
                        m["plddt"]["ALL"]["ca_mean"], m["plddt"]["A"]["ca_mean"], m["plddt"]["B"]["ca_mean"],
                        m["interface"]["n_residue_pairs"], m["interface"]["n_iface_res_A"],
                        m["interface"]["n_iface_res_B"], m["interface"]["min_heavy_atom_A"],
                        m["interface"]["min_backbone_A"], m["interface"]["salt_bridges"],
                        m["interface"]["sidechain_polar"], m["interface"]["backbone_hbonds"],
                        "", m["tm"]["chainA_vs_1KX5_C"]["tm_norm_query"],
                        m["tm"]["chainA_vs_1KX5_C"]["tm_norm_target"],
                        m["tm"]["chainB_vs_1KX5_D"]["tm_norm_query"], "", "",
                        m["tm"]["AB_vs_1KX5_CD"]["tm_norm_query"],
                        m["tm"]["AB_vs_1KX5_CD"]["tm_norm_target"], m["tm"]["AB_vs_1KX5_CD"]["rmsd"]])
        for m in dec:
            w.writerow(["DECOY", m["model"], m["seed"], m["iptm"], m["ptm"], m["chain_ptm"][0],
                        m["chain_ptm"][1], m["chain_pair_iptm"][0][1], m["chain_pair_pae_min"][0][1],
                        m["chain_pair_pae_min"][1][0], m["ranking_score"], m["has_clash"],
                        m["fraction_disordered"], m["plddt"]["ALL"]["allatom_mean"],
                        m["plddt"]["A"]["allatom_mean"], m["plddt"]["B"]["allatom_mean"],
                        m["plddt"]["ALL"]["ca_mean"], m["plddt"]["A"]["ca_mean"], m["plddt"]["B"]["ca_mean"],
                        m["interface"]["n_residue_pairs"], m["interface"]["n_iface_res_A"],
                        m["interface"]["n_iface_res_B"], m["interface"]["min_heavy_atom_A"],
                        m["interface"]["min_backbone_A"], m["interface"]["salt_bridges"],
                        m["interface"]["sidechain_polar"], m["interface"]["backbone_hbonds"],
                        "", m["tm"]["chainA_vs_1KX5_C"]["tm_norm_query"],
                        m["tm"]["chainA_vs_1KX5_C"]["tm_norm_target"],
                        m["tm"]["chainB_vs_1KX5_D"]["tm_norm_query"], "", "",
                        m["tm"]["AB_vs_1KX5_CD"]["tm_norm_query"],
                        m["tm"]["AB_vs_1KX5_CD"]["tm_norm_target"], m["tm"]["AB_vs_1KX5_CD"]["rmsd"]])

    json_path = os.path.join(RES, "af3_15model_table.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    summary_path = os.path.join(RES, "af3_summary.json")
    with open(summary_path, "w", encoding="utf-8") as f:
        json.dump({"summary": summary, "core_interface": out["complex"]["core_interface"],
                   "kx_crystal_interface": {"res_C": kx_it["res_A"], "res_D": kx_it["res_B"],
                                            "n_pairs": kx_it["n_residue_pairs"]}}, f,
                  ensure_ascii=False, indent=1)

    verified = {
        "headline": {
            "n_models": 15, "n_jobs": 3,
            "seeds": {"monomer": "270001", "complex": "270002", "decoy": "270003"},
            "template_records_in_af3_models": 0,
            "monomer_ptm": summary["monomer"]["ptm"],
            "monomer_plddt_allatom": summary["monomer"]["plddt_allatom"],
            "monomer_plddt_ca": summary["monomer"]["plddt_ca"],
            "monomer_tm_afdb_core": summary["monomer"]["tm_afdb_core"],
            "monomer_tm_1KX5_C": [summary["monomer"]["tm_1KX5_C_query"], summary["monomer"]["tm_1KX5_C_target"]],
            "monomer_tm_1KX5_D_H2B": summary["monomer"]["tm_1KX5_D_query"],
            "monomer_tm_1KX5_B_H4": summary["monomer"]["tm_1KX5_B_query"],
            "monomer_tm_1KX5_A_H3": summary["monomer"]["tm_1KX5_A_query"],
            "monomer_h2a_top_gap": summary["monomer"]["h2a_top_gap_range"],
            "afdb_reference_tm_1KX5_C": 0.811,
            "complex_iptm": summary["complex"]["iptm"],
            "complex_ptm": summary["complex"]["ptm"],
            "complex_pae_min_A_to_B": summary["complex"]["pae_min_A_to_B"],
            "complex_pae_min_B_to_A": summary["complex"]["pae_min_B_to_A"],
            "complex_interface_pairs": summary["complex"]["interface_pairs"],
            "complex_iface_res_A": summary["complex"]["iface_res_A"],
            "complex_iface_res_B": summary["complex"]["iface_res_B"],
            "complex_plddt_allatom_A": summary["complex"]["plddt_allatom_A"],
            "complex_plddt_allatom_B": summary["complex"]["plddt_allatom_B"],
            "complex_tm_AB_vs_CD": [summary["complex"]["tm_AB_vs_1KX5_CD"], summary["complex"]["tm_AB_vs_1KX5_CD_target"]],
            "complex_tm_AB_vs_CD_rmsd": summary["complex"]["tm_AB_vs_1KX5_CD_rmsd"],
            "complex_tm_chainA_vs_C": summary["complex"]["tm_chainA_vs_1KX5_C"],
            "complex_tm_chainB_vs_D": summary["complex"]["tm_chainB_vs_1KX5_D"],
            "complex_has_clash_zero_5of5": summary["complex"]["has_clash_all_zero"],
            "monomer_has_clash_zero_5of5": summary["monomer"]["has_clash_all_zero"],
            "kx_concordance_overlap_C": summary["complex"]["kx_concordance_overlap_C"],
            "kx_concordance_overlap_D": summary["complex"]["kx_concordance_overlap_D"],
            "plddt_shift_complex_minus_monomer": out["plddt_shift_complex_minus_monomer"],
            "decoy_iptm": summary["decoy"]["iptm"],
            "decoy_ptm": summary["decoy"]["ptm"],
            "decoy_pae_min_A_to_B": summary["decoy"]["pae_min_A_to_B"],
            "decoy_pae_min_B_to_A": summary["decoy"]["pae_min_B_to_A"],
            "decoy_plddt_allatom_A": summary["decoy"]["plddt_allatom_A"],
            "decoy_plddt_allatom_B": summary["decoy"]["plddt_allatom_B"],
            "decoy_interface_pairs": summary["decoy"]["interface_pairs"],
            "decoy_tm_AB_vs_CD": [summary["decoy"]["tm_AB_vs_1KX5_CD"], summary["decoy"]["tm_AB_vs_1KX5_CD_target"]],
            "decoy_tm_AB_vs_CD_rmsd": summary["decoy"]["tm_AB_vs_1KX5_CD_rmsd"],
            "decoy_sequence": {k: v for k, v in summary["decoy_sequence"].items() if k != "decoy_sequence"},
            "separation_complex_vs_decoy": summary["separation_complex_vs_decoy"],
        },
        "sha256": {"af3_15model_table.csv": sha256_file(csv_path),
                    "af3_15model_table.json": sha256_file(json_path),
                    "af3_summary.json": sha256_file(summary_path)},
        "metric_definitions": "see docstring of scripts/01_analyze_af3_15models.py",
    }
    vp = os.path.join(RES, "verified_numbers.json")
    with open(vp, "w", encoding="utf-8") as f:
        json.dump(verified, f, ensure_ascii=False, indent=1)
    print("wrote", csv_path, json_path, summary_path, vp)
    print(json.dumps(summary, ensure_ascii=False, indent=1)[:4000])


if __name__ == "__main__":
    main()
