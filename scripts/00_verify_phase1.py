#!/usr/bin/env python3
# 업데이트: 2026-12-27 15:58 KST
"""00_verify_phase1.py — Claude Conjecture #270 (deep-sea bacterial CIS histone H2A).

Re-verifies, from the local primary files (research/cis-h2a-270/), every Phase-1 fact
that the manuscript, figures and the template-circularity argument rely on:

  * Conjecture page record (data/page-270-v1.live.json): id 270, version 1, status
    conjecture, released_at 2026-12-17T16:21:40Z, content_sha256.
  * Prior-audit ledger: results/novelty_ledger.json -> 0 dedicated prior audits in the
    searched public indexes (scoped statement, not a priority claim).
  * UniProt A0A1I2WKQ9 entryType Inactive / DELETED; UniParc UPI0008EF530F; RefSeq
    WP_090445769.1 active and 100 % identical to the 654-aa AFDB sequence.
  * AlphaFold DB v6 model AF-A0A1I2WKQ9-F1-model_v6.cif: `_ma_template_details` loop
    lists FOUR H2A/macroH2A templates (1ID3 C, 1U35 G, 5Z23 C, 2F8N G); AFDB pLDDT
    means; TM-align (tmtools) of AFDB 549-654 against PDB 1KX5 chains
    (C/G = H2A, D/H = H2B, A/E = H3, B/F = H4; auth_asym_id).
  * Sequence identity (BLOSUM62 local) of the 106-aa H2A core vs Xenopus H2A P06897
    and other histones; Pfam HMM scores PF00125 / PF16211 / PF00808 / PF13699.
  * Sediment contig CFAFJS010000015.1 (52,488 bp): Pyrodigal ORFs, gene29/30/31 cargo
    calls (PF13699), gene30 PF00125 594-662, GC3, N-terminal identity, CIS structural
    gene HMM hits, tail-fibre profile check.
  * Template-free evidence for the 15 AF3 models (3 jobs x 5): ZERO `_ma_template`
    records in every model CIF, no templates/ directory, msas/ present, job-request
    checks (name, seed 270001/270002/270003, useStructureTemplate false, sequences
    identical to the inputs/*.json submitted), and the shuffled-decoy sequence check
    (same amino-acid composition as the true H2A core, E1 fixed, 7/106 = 6.6 % identity).

Reads (default research root ../../../research/cis-h2a-270, --research to override):
    data/page-270-v1.live.json
    data/uniprot_A0A1I2WKQ9.json, data/uniparc_UPI0008EF530F.json,
    data/afdb_api_A0A1I2WKQ9.json, data/AF-A0A1I2WKQ9-F1-model_v6.cif,
    data/AF-A0A1I2WKQ9-F1-confidence_v6.json, data/1KX5.cif,
    data/uniprot_P06897_XenH2A.json, uniprot_P04908.json, uniprot_P0C0S5.json,
    uniprot_P33778.json, uniprot_P68431.json, uniprot_P62805.json, uniprot_P48781.json,
    data/WP_090445769.1.fasta, data/CFAFJS010000015.1.gb,
    data/PF00125.hmm, PF16211.hmm, PF00808.hmm, PF13699.hmm, data/cis_hmms/*.hmm,
    results/novelty_ledger.json,
    af3_h2a_core_monomer/*, af3_h2a_xenh2b_complex/*, af3_h2a_shuffled_decoy/*.
Writes:
    results/phase1_verification.json
    results/phase1_contig_genes.tsv (copy of research contig gene table)
"""
from __future__ import annotations

import argparse
import csv
import glob
import hashlib
import json
import os
import re
import shutil
import statistics

import numpy as np

from Bio import SeqIO
from Bio.Align import PairwiseAligner, substitution_matrices
from Bio.Data.PDBData import protein_letters_3to1
from Bio.PDB import MMCIFParser
import pyhmmer
from pyhmmer.easel import Alphabet, TextSequence
from pyhmmer.plan7 import HMMFile
import pyrodigal
import tmtools

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PKG))
DEFAULT_RESEARCH = os.path.join(ROOT, "research", "cis-h2a-270")
RES = os.path.join(PKG, "results")

TEMPLATE_DESC = {
    ("1ID3", "C"): ("HISTONE H2A.1", "P04911", "yeast nucleosome core H2A"),
    ("1U35", "G"): ("H2A histone family / macroH2A", "O75367", "macroH2A histone domain nucleosome"),
    ("5Z23", "C"): ("Histone H2A type 1-B/E", "P04908", "human nucleosome H2A"),
    ("2F8N", "G"): ("Core histone macro-H2A.1", "O75367", "hybrid macroH2A nucleosome"),
}

KX_CHAINS = [("C", "H2A C"), ("G", "H2A G"), ("D", "H2B D"), ("H", "H2B H"),
             ("A", "H3 A"), ("E", "H3 E"), ("B", "H4 B"), ("F", "H4 F")]


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_str(s):
    return hashlib.sha256(s.encode()).hexdigest()


def read_template_loops(cif_path):
    """Parse `_ma_template_details` and `_ma_template_ref_db_details` loops from mmCIF."""
    lines = open(cif_path, encoding="utf-8", errors="replace").read().splitlines()

    def loop_for(prefix):
        i = 0
        while i < len(lines):
            if lines[i].strip().startswith(prefix + "."):
                cols = []
                j = i
                while j < len(lines) and lines[j].strip().startswith(prefix + "."):
                    cols.append(lines[j].strip().split(".", 1)[1])
                    j += 1
                rows = []
                k = j
                while k < len(lines):
                    s = lines[k].strip()
                    if s in ("#", "") or s.startswith("_") or s.startswith("loop_"):
                        break
                    parts = s.split()
                    if len(parts) >= len(cols):
                        rows.append(dict(zip(cols, parts[:len(cols)])))
                    k += 1
                return rows
            i += 1
        return []

    details = loop_for("_ma_template_details")
    refdb = loop_for("_ma_template_ref_db_details")
    # template_id in refdb is an integer ordinal that matches template_data_id in details
    return details, refdb


def parse_pdb_chain(structure, chain_id):
    c, s = [], []
    for r in structure[0][chain_id]:
        if r.id[0] == " " and "CA" in r and r.resname in protein_letters_3to1:
            c.append(r["CA"].coord)
            s.append(protein_letters_3to1[r.resname])
    return np.array(c, dtype=np.float64), "".join(s)


def tm_align(cx, cy, sx, sy):
    r = tmtools.tm_align(cx, cy, sx, sy)
    aligned = sum(1 for a, b in zip(r.seqxA, r.seqyA) if a != "-" and b != "-")
    return {"tm_norm_model": round(float(r.tm_norm_chain1), 3),
            "tm_norm_target": round(float(r.tm_norm_chain2), 3),
            "rmsd": round(float(r.rmsd), 2),
            "aligned_residues": int(aligned)}


def identity_local(aligner, a, b):
    A = aligner.align(a, b)[0]
    s1, s2 = str(A[0]), str(A[1])
    m = sum(x == y and x != "-" for x, y in zip(s1, s2))
    cols = sum(x != "-" and y != "-" for x, y in zip(s1, s2))
    return {"matches": int(m), "aligned_columns": int(cols),
            "identity_pct": round(100 * m / cols, 1), "score": round(float(A.score), 1)}


def hmm_scan(hmm_paths, seq_dict):
    alphabet = Alphabet.amino()
    dings = [TextSequence(name=k.encode(), sequence=v).digitize(alphabet) for k, v in seq_dict.items()]
    hmms = []
    for p in hmm_paths:
        for h in HMMFile(p):
            hmms.append(h)
    out = {}
    for hits in pyhmmer.hmmsearch(hmms, dings, E=10.0):
        h = hits.query
        acc = h.accession.split(".")[0]
        rows = []
        for hit in hits:
            nm = hit.name.decode() if isinstance(hit.name, bytes) else hit.name
            doms = [(int(d.alignment.target_from), int(d.alignment.target_to)) for d in list(hit.domains)[:3]]
            rows.append({"seq": nm, "score": round(float(hit.score), 1),
                         "evalue": float(hit.evalue),
                         "above_gathering": bool(hit.score >= h.cutoffs.gathering[0]),
                         "domains": doms})
        out[acc] = {"hmm": h.accession, "name": h.name,
                    "gathering": round(float(h.cutoffs.gathering[0]), 1), "hits": rows}
    return out


def gc3(dna):
    codons = [dna[i:i + 3] for i in range(0, len(dna) - 2, 3)]
    return round(sum(c[2] in "GCgc" for c in codons) / len(codons), 4)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--research", default=DEFAULT_RESEARCH)
    args = ap.parse_args()
    R = args.research
    D = os.path.join(R, "data")
    os.makedirs(RES, exist_ok=True)
    res = {}

    # ---------------------------------------------------------------- conjecture page
    page = json.load(open(os.path.join(D, "page-270-v1.live.json"), encoding="utf-8"))
    res["conjecture"] = {
        "id": page.get("id"), "version": page.get("version"), "status": page.get("status"),
        "released_at": page.get("released_at"), "content_sha256": page.get("content_sha256"),
        "title": page.get("body", {}).get("title"),
        "url": "https://conjectures.claude.com/genome-gazing/270",
    }

    # ---------------------------------------------------------------- prior-audit ledger
    ledger = json.load(open(os.path.join(R, "results", "novelty_ledger.json"), encoding="utf-8"))
    src = ledger.get("sources", {})
    src_list = ([{"source": k, "result": v.get("result") if isinstance(v, dict) else str(v)} for k, v in src.items()]
                if isinstance(src, dict) else
                [{"source": s.get("source") or s.get("name"), "result": s.get("result") or s.get("outcome")}
                 for s in src])
    res["prior_audit_ledger"] = {
        "checked_at_kst": ledger.get("checked_at_kst"),
        "verdict": ledger.get("verdict"),
        "site_state": ledger.get("site_state"),
        "n_sources": len(src_list),
        "sources": src_list,
        "meta_audits_not_counted": ledger.get("meta_audits_not_counted"),
        "limitations": ledger.get("limitations"),
    }

    # ---------------------------------------------------------------- accession status
    u = json.load(open(os.path.join(D, "uniprot_A0A1I2WKQ9.json"), encoding="utf-8"))
    up = json.load(open(os.path.join(D, "uniparc_UPI0008EF530F.json"), encoding="utf-8"))
    afa = json.load(open(os.path.join(D, "afdb_api_A0A1I2WKQ9.json"), encoding="utf-8"))[0]
    afseq = afa["sequence"]
    core = afseq[548:654]
    refseq_seq = str(next(SeqIO.parse(os.path.join(D, "WP_090445769.1.fasta"), "fasta")).seq)
    xrefs = up.get("uniParcCrossReferences", [])
    res["accession"] = {
        "primary": "A0A1I2WKQ9",
        "uniprot_entryType": u.get("entryType"),
        "inactiveReason": u.get("inactiveReason"),
        "uniParc": up.get("uniParcId"),
        "refseq": [{"id": x.get("id"), "version": x.get("version"), "active": x.get("active"),
                    "accession": f"{x.get('id')}.{x.get('version')}",
                    "organism": x.get("organism", {}).get("scientificName") if isinstance(x.get("organism"), dict) else x.get("organism"),
                    "proteinName": x.get("proteinName")}
                   for x in xrefs if x.get("database") == "RefSeq"],
        "refseq_sequence_length": len(refseq_seq),
        "afdb_sequence_length": len(afseq),
        "afdb_eq_refseq_identical": bool(refseq_seq == afseq),
        "sequence_sha256": sha256_str(afseq),
        "core_549_654": core,
        "core_length": len(core),
        "core_sha256": sha256_str(core),
    }

    # ---------------------------------------------------------------- AFDB templates & pLDDT
    afdb_cif = os.path.join(D, "AF-A0A1I2WKQ9-F1-model_v6.cif")
    details, refdb = read_template_loops(afdb_cif)
    ref_by_tid = {r["template_id"]: r for r in refdb}
    templates = []
    for det in details:
        tid = det.get("template_id")
        code = ref_by_tid.get(tid, {}).get("db_accession_code")
        chain = det.get("template_auth_asym_id")
        desc, uniprot, note = TEMPLATE_DESC.get((code, chain), ("", "", ""))
        templates.append({
            "ordinal": int(det.get("ordinal_id")), "target_asym_id": det.get("target_asym_id"),
            "pdb": code, "chain": chain, "template_origin": det.get("template_origin"),
            "description": desc, "uniprot": uniprot, "context": note,
        })
    conf = json.load(open(os.path.join(D, "AF-A0A1I2WKQ9-F1-confidence_v6.json"), encoding="utf-8"))

    def mean_pl(a, b):
        return round(statistics.mean([v for x, v in zip(conf["residueNumber"], conf["confidenceScore"])
                                      if a <= x <= b]), 2)

    res["afdb"] = {
        "latestVersion": afa.get("latestVersion"),
        "modelCreatedDate": afa.get("modelCreatedDate"),
        "sequenceVersionDate": afa.get("sequenceVersionDate"),
        "globalMetricValue": afa.get("globalMetricValue"),
        "fractions": {"veryLow": afa.get("fractionPlddtVeryLow"), "low": afa.get("fractionPlddtLow"),
                      "confident": afa.get("fractionPlddtConfident"), "veryHigh": afa.get("fractionPlddtVeryHigh")},
        "cif_bytes": os.path.getsize(afdb_cif),
        "cif_sha256": sha256_file(afdb_cif),
        "plddt_mean": {"1_654": mean_pl(1, 654), "1_548": mean_pl(1, 548),
                       "549_654": mean_pl(549, 654), "557_654": mean_pl(557, 654),
                       "200_500": mean_pl(200, 500)},
        "n_template_details": len(details),
        "n_template_ref_db": len(refdb),
        "templates": templates,
    }

    # ---------------------------------------------------------------- AFDB TM-align vs 1KX5
    parser = MMCIFParser(QUIET=True)
    af = parser.get_structure("af", afdb_cif)
    kx = parser.get_structure("kx", os.path.join(D, "1KX5.cif"))
    cx, sx = parse_pdb_chain(af, "A")
    # restrict AFDB chain A to 549-654
    cxs, sxs, k = [], [], 0
    for r in af[0]["A"]:
        if r.id[0] == " " and 549 <= r.id[1] <= 654 and "CA" in r and r.resname in protein_letters_3to1:
            cxs.append(r["CA"].coord)
            sxs.append(protein_letters_3to1[r.resname])
    cxs = np.array(cxs, dtype=np.float64)
    sxs = "".join(sxs)
    tm_afdb = []
    for ch, label in KX_CHAINS:
        cy, sy = parse_pdb_chain(kx, ch)
        r = tm_align(cxs, cy, sxs, sy)
        r.update({"chain": ch, "label": label, "target_length": len(sy)})
        tm_afdb.append(r)
    res["afdb_tm_align_549_654_vs_1KX5"] = tm_afdb

    # ---------------------------------------------------------------- sequence identity & HMM
    ctrl_files = {
        "P06897_XenH2A": "uniprot_P06897_XenH2A.json", "P04908_HsH2A": "uniprot_P04908.json",
        "P0C0S5_HsH2AZ": "uniprot_P0C0S5.json", "P33778_HsH2B": "uniprot_P33778.json",
        "P68431_HsH3": "uniprot_P68431.json", "P62805_HsH4": "uniprot_P62805.json",
        "P48781_HMf1": "uniprot_P48781.json",
    }
    controls = {k2: json.load(open(os.path.join(D, fn), encoding="utf-8"))["sequence"]["value"]
                for k2, fn in ctrl_files.items()}
    al = PairwiseAligner()
    al.mode = "local"
    al.substitution_matrix = substitution_matrices.load("BLOSUM62")
    al.open_gap_score = -5
    al.extend_gap_score = -0.5
    res["core_vs_histones_identity_local"] = {k2: identity_local(al, core, v) for k2, v in controls.items()}

    hmm_paths = [os.path.join(D, f) for f in ("PF00125.hmm", "PF16211.hmm", "PF00808.hmm", "PF13699.hmm")]
    seqs = {"AF_A0A1I2WKQ9": afseq}
    seqs.update(controls)
    res["hmm_scan"] = hmm_scan(hmm_paths, seqs)

    # ---------------------------------------------------------------- contig (gene calling etc.)
    gb = os.path.join(D, "CFAFJS010000015.1.gb")
    rec = SeqIO.read(gb, "genbank")
    dna = str(rec.seq)
    gf = pyrodigal.GeneFinder(meta=True)
    genes = gf.find_genes(bytes(rec.seq))
    proteins = [str(g.translate()).rstrip("*") for g in genes]

    contig_hmms = [os.path.join(D, f) for f in ("PF13699.hmm", "PF00125.hmm", "PF16211.hmm", "PF00808.hmm")]
    contig_hmms += sorted(glob.glob(os.path.join(D, "cis_hmms", "*.hmm")))
    contig_seqs = {f"gene{i:02d}": p for i, p in enumerate(proteins, 1)}
    chits = hmm_scan(contig_hmms, contig_seqs)
    hits_by_gene = {g: [] for g in contig_seqs}
    for acc, v in chits.items():
        for h in v["hits"]:
            if h["score"] < 15:
                continue
            hits_by_gene[h["seq"]].append({"pfam": acc, "name": v["name"], "score": h["score"],
                                           "evalue": h["evalue"], "gathering": v["gathering"],
                                           "above_gathering": h["above_gathering"], "domains": h["domains"]})
    gene_pos = {f"gene{i:02d}": {"start": int(g.begin), "end": int(g.end),
                                 "strand": "+" if g.strand == 1 else "-", "aa_length": len(p)}
                for i, (g, p) in enumerate(zip(genes, proteins), 1)}
    g30 = genes[29]
    dna30 = dna[g30.begin - 1:g30.end]
    al2 = PairwiseAligner()
    al2.mode = "global"
    al2.substitution_matrix = substitution_matrices.load("BLOSUM62")
    al2.open_gap_score = -10
    al2.extend_gap_score = -0.5

    def pid(a, b):
        A = al2.align(a, b)[0]
        s1, s2 = str(A[0]), str(A[1])
        m = sum(x == y and x != "-" for x, y in zip(s1, s2))
        cols = sum(x != "-" and y != "-" for x, y in zip(s1, s2))
        return {"matches": int(m), "aligned_columns": int(cols), "identity_pct": round(100 * m / cols, 1)}

    res["contig"] = {
        "accession": "CFAFJS010000015.1", "length_bp": len(dna),
        "assembly": "GCA_983167995.1", "bioproject": "PRJEB73266",
        "biosample_tpa": "SAMEA122371820", "organism": "Flavivirga sp.",
        "cds_features_in_tpa_record": len([f for f in rec.features if f.type == "CDS"]),
        "pyrodigal_orf_count": len(genes),
        "pyrodigal_strands": sorted(set("+" if g.strand == 1 else "-" for g in genes)),
        "gene29": {**gene_pos["gene29"], "domains": hits_by_gene["gene29"]},
        "gene30": {**gene_pos["gene30"], "domains": hits_by_gene["gene30"]},
        "gene31": {**gene_pos["gene31"], "domains": hits_by_gene["gene31"]},
        "gene30_gc3": {"whole_gene": gc3(dna30), "nt_1_593": gc3(dna30[:593 * 3]),
                       "nt_594_686": gc3(dna30[593 * 3:])},
        "nterm_200aa_identity": {
            "gene29_vs_gene30": pid(proteins[28][:200], proteins[29][:200]),
            "gene29_vs_gene31": pid(proteins[28][:200], proteins[30][:200]),
            "gene30_vs_gene31": pid(proteins[29][:200], proteins[30][:200]),
        },
        "structural_genes_above_gathering": {
            g: [h for h in hits_by_gene[g] if h["above_gathering"]]
            for g in ("gene07", "gene11", "gene15", "gene16", "gene18", "gene21", "gene22")
        },
        "structural_genes_below_gathering": {
            g: [h for h in hits_by_gene[g] if not h["above_gathering"]]
            for g in ("gene07", "gene11", "gene15", "gene16", "gene18", "gene21", "gene22")
            if any(not h["above_gathering"] for h in hits_by_gene[g])
        },
        "tail_fibre_hits": {g: [h for h in hits_by_gene[g]
                                if h["pfam"] in ("PF03335", "PF03406", "PF05268", "PF06820")]
                            for g in hits_by_gene if any(h["pfam"] in ("PF03335", "PF03406", "PF05268", "PF06820")
                                                          for h in hits_by_gene[g])},
        "gene30_sequence": proteins[29],
    }

    # copy the research contig gene table (regenerating is done by research script; copy as-is)
    src_tsv = os.path.join(R, "results", "contig_genes.tsv")
    if os.path.exists(src_tsv):
        shutil.copyfile(src_tsv, os.path.join(RES, "phase1_contig_genes.tsv"))

    # ---------------------------------------------------------------- AF3 template-free checks
    af3_dirs = {"monomer": os.path.join(R, "af3_h2a_core_monomer"),
                "complex": os.path.join(R, "af3_h2a_xenh2b_complex"),
                "decoy": os.path.join(R, "af3_h2a_shuffled_decoy")}
    tmpl_counts, tmpl_dirs, msa_dirs, n_models = {}, [], [], 0
    job_checks = []
    exp = {
        "monomer": {"name": "CIS270_duganella_h2a_core_monomer", "seed": "270001",
                    "input": os.path.join(PKG, "inputs", "CIS270_duganella_h2a_core_monomer.json")},
        "complex": {"name": "CIS270_duganella_h2a_core_xenh2b_complex", "seed": "270002",
                    "input": os.path.join(PKG, "inputs", "CIS270_duganella_h2a_core_xenh2b_complex.json")},
        "decoy": {"name": "CIS270_h2a_shuffled_xenh2b_decoy", "seed": "270003",
                  "input": os.path.join(PKG, "inputs", "CIS270_h2a_shuffled_xenh2b_decoy.json")},
    }
    for label, d in af3_dirs.items():
        cifs = sorted(glob.glob(os.path.join(d, "*model_*.cif")))
        n_models += len(cifs)
        for p in cifs:
            txt = open(p, encoding="utf-8", errors="replace").read()
            n = len(re.findall(r"_ma_template_details\.", txt)) + len(re.findall(r"_ma_template_ref_db_details\.", txt))
            n += len(re.findall(r"^_ma_template", txt, flags=re.M))
            tmpl_counts[os.path.basename(p)] = n
        for sub in os.listdir(d):
            if os.path.isdir(os.path.join(d, sub)) and "template" in sub.lower():
                tmpl_dirs.append(os.path.join(os.path.basename(d), sub))
        if os.path.isdir(os.path.join(d, "msas")):
            msa_dirs.append(os.path.basename(d))
        # submitted job request(s)
        jr_files = sorted(glob.glob(os.path.join(d, "*_job_request.json")))
        inp = json.load(open(exp[label]["input"], encoding="utf-8"))[0]
        for jf in jr_files:
            jr = json.load(open(jf, encoding="utf-8"))
            jr0 = jr[0] if isinstance(jr, list) else jr
            seqs_jr = [s["proteinChain"] for s in jr0.get("sequences", []) if "proteinChain" in s]
            seqs_in = [s["proteinChain"] for s in inp.get("sequences", []) if "proteinChain" in s]
            job_checks.append({
                "job": label,
                "job_request_file": os.path.basename(jf),
                "name_matches_input": jr0.get("name") == inp.get("name") == exp[label]["name"],
                "seed_matches_expected": [str(x) for x in jr0.get("modelSeeds", [])] == [exp[label]["seed"]],
                "seed": [str(x) for x in jr0.get("modelSeeds", [])],
                "useStructureTemplate": [s.get("useStructureTemplate") for s in seqs_jr],
                "all_useStructureTemplate_false": all(s.get("useStructureTemplate") is False for s in seqs_jr),
                "sequences_identical_to_input": [s.get("sequence") for s in seqs_jr] == [s.get("sequence") for s in seqs_in],
                "chain_lengths": [len(s.get("sequence", "")) for s in seqs_jr],
                "counts": [s.get("count") for s in seqs_jr],
                "dialect": jr0.get("dialect"), "version": jr0.get("version"),
            })
    res["af3_template_free"] = {
        "n_models": n_models,
        "n_jobs": len(af3_dirs),
        "template_records_per_model_cif": tmpl_counts,
        "template_record_total": int(sum(tmpl_counts.values())),
        "template_dirs": tmpl_dirs,
        "msa_dirs_present": msa_dirs,
        "job_checks": job_checks,
    }

    # decoy sequence check (composition-matched shuffle of the true 106-aa H2A core)
    true_core = core
    dec_input = json.load(open(exp["decoy"]["input"], encoding="utf-8"))[0]
    dec_core = dec_input["sequences"][0]["proteinChain"]["sequence"]
    res["decoy_sequence"] = {
        "length": len(dec_core),
        "same_length_as_true_core": len(dec_core) == len(true_core),
        "identical_positions": int(sum(a == b for a, b in zip(true_core, dec_core))),
        "identity_pct": round(100 * sum(a == b for a, b in zip(true_core, dec_core)) / len(true_core), 1),
        "same_amino_acid_composition": bool(sorted(true_core) == sorted(dec_core)),
        "position1_fixed_E": bool(dec_core[0] == true_core[0] == "E"),
        "chainB_identical_to_complex_job": bool(
            dec_input["sequences"][1]["proteinChain"]["sequence"]
            == json.load(open(exp["complex"]["input"], encoding="utf-8"))[0]["sequences"][1]["proteinChain"]["sequence"]),
        "decoy_sequence": dec_core,
    }

    # ---------------------------------------------------------------- consolidated checks
    res["checks"] = {
        "conjecture_v1_open": page.get("version") == 1 and page.get("status") == "conjecture",
        "uniprot_deleted": (u.get("entryType") == "Inactive"
                            and (u.get("inactiveReason") or {}).get("inactiveReasonType") == "DELETED"),
        "refseq_active_and_identical": res["accession"]["refseq"][0]["active"] is True
                                       and res["accession"]["afdb_eq_refseq_identical"],
        "afdb_four_h2a_templates": len(templates) == 4
                                   and [(t["pdb"], t["chain"]) for t in templates]
                                   == [("1ID3", "C"), ("1U35", "G"), ("5Z23", "C"), ("2F8N", "G")],
        "afdb_tm_vs_1kx5_C_0.811": abs(tm_afdb[0]["tm_norm_model"] - 0.811) < 0.0015,
        "contig_52488bp_35orfs": len(dna) == 52488 and len(genes) == 35,
        "gene30_pf13699_pf00125": any(h["pfam"] == "PF13699" for h in hits_by_gene["gene30"])
                                  and any(h["pfam"] == "PF00125" for h in hits_by_gene["gene30"]),
        "af3_zero_template_records": int(sum(tmpl_counts.values())) == 0,
        "af3_no_template_dir": len(tmpl_dirs) == 0,
        "af3_15_models_3_jobs": n_models == 15 and len(af3_dirs) == 3,
        "decoy_shuffle_ok": res["decoy_sequence"]["same_amino_acid_composition"]
                            and res["decoy_sequence"]["position1_fixed_E"]
                            and res["decoy_sequence"]["identity_pct"] == 6.6,
        "af3_job_checks_all_true": all(j["name_matches_input"] and j["seed_matches_expected"]
                                       and j["all_useStructureTemplate_false"]
                                       and j["sequences_identical_to_input"]
                                       for j in job_checks),
        "prior_audits_zero": str(ledger.get("verdict", "")).lower().find("0") >= 0,
    }

    outp = os.path.join(RES, "phase1_verification.json")
    with open(outp, "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    print("wrote", outp)
    print(json.dumps(res["checks"], ensure_ascii=False, indent=1))
    print("templates:", [(t["pdb"], t["chain"], t["description"]) for t in templates])
    print("AFDB TM 1KX5 C:", tm_afdb[0])
    print("AFDB pLDDT 549-654:", res["afdb"]["plddt_mean"]["549_654"])
    print("contig:", res["contig"]["length_bp"], "bp,", res["contig"]["pyrodigal_orf_count"], "ORFs; gene30",
          res["contig"]["gene30"]["aa_length"], "aa; GC3", res["contig"]["gene30_gc3"])
    print("AF3 template records total:", res["af3_template_free"]["template_record_total"],
          "over", res["af3_template_free"]["n_models"], "models")


if __name__ == "__main__":
    main()
