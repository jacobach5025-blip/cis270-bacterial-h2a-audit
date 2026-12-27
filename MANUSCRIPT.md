# Template-free AlphaFold 3 audit of a deep-sea bacterial CIS histone H2A fusion (Claude Conjecture #270): AFDB template circularity, a 15-model AF3 test (monomer 106 aa, H2A–H2B complex and a composition-matched shuffled decoy), and a scoped prior-audit ledger

**업데이트: 2026-12-27 16:45 KST** · **Version 1.0.0 — published (Release v1.0.0 · Zenodo record 25679399)** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)**

**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)
**DOI:** [10.5281/zenodo.25679399](https://doi.org/10.5281/zenodo.25679399) (v1.0.0 Version DOI; Concept DOI [10.5281/zenodo.25679398](https://doi.org/10.5281/zenodo.25679398); Zenodo record <https://zenodo.org/records/25679399>)
**Conjecture audited:** Claude Conjecture #270, *"A deep-sea bacterium may load its contractile injection system with a histone H2A fusion protein"*, Version 1, released 2026-12-17T16:21:40Z, <https://conjectures.claude.com/genome-gazing/270> (status `conjecture`, Open; page `content_sha256 d18951086a9534d358b17b915ca0f70fcd14eddf8db51175dedfdd4c8c8a7449`).
**Licence:** code MIT (`LICENSE`) · text, tables, figures CC BY 4.0 (`LICENSE-DATA`) · AF3-derived data under the AlphaFold Server Output Terms of Use (`terms_of_use.md`).

> **AlphaFold Server Output Terms of Use** apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed in this package. Only derived statistics (scores, distances, contacts, residue lists, TM-scores, RMSDs) are reported.

> **Honest-scope notice (업데이트: 2026-12-27 16:45 KST).** In the public indexes searched on 2026-12-27 (Zenodo snapshot, GitHub repository/issue search, Europe PMC, OpenAlex, Crossref, PostPrint, cached general web, hub snapshots) **no dedicated prior independent audit of Conjecture #270 was found (0 teams)**; this is a statement about those indexes only (X was not searched — **[미확인]**) and is **not a priority claim**. The conjecture's large-scale numbers (94 relatives / 9 H2A cores / 3 phyla; 66,725,340 AFDB chains / 4,528 C-terminal DUF4157 screen; 7-core surface conservation; clam-shell copies) were **not reproduced [미확인]**. No wet-lab experiment was performed: in vitro and in vivo CIS loading, H2B binding and chromatin function remain **untested**. The three AF3 jobs are template-free at the *input* level only (`useStructureTemplate: false`, 0 template records); AF3 uses MSAs and its weights can retain parametric memory. All models of a job share **one seed** (not independent replicates). The shuffled decoy is **unfolded**, so a **folded non-H2A histone-fold control (H3/H4/bacterial histone) remains unrun**.

---

## Abstract

**Background.** Claude Conjecture #270 (Version 1, 2026-12-17) proposes that a deep-sea bacterium encodes a contractile injection system (CIS; eCIS-like) whose cargo is a **DUF4157/PF13699 eCIS-core fusion with a C-terminal histone H2A core**: among three tandem cargo genes at the end of a 52.5-kb sediment contig, the middle one (`gene30`, 686 aa) carries a C-terminal region reported to match *Xenopus* H2A and to be structurally similar to H2A (AFDB model `AF-A0A1I2WKQ9-F1` v6, TM 0.81). That structure evidence is potentially circular: the AFDB model is built from H2A templates.

**Methods.** Two phases, both local and computational. *Phase 1 (re-verification from primary records):* conjecture page record; a scoped prior-audit ledger; UniProt/UniParc/RefSeq status of `A0A1I2WKQ9`; parsing of the AFDB v6 mmCIF `_ma_template_details` loop; AFDB pLDDT profile; TM-align (tmtools) of AFDB 549–654 against PDB 1KX5 histone chains (auth_asym_id C/G = H2A, D/H = H2B, A/E = H3, B/F = H4); BLOSUM62-local sequence identity to seven histone controls; Pfam HMM scans (PF00125, PF16211, PF00808, PF13699); re-calling ORFs of contig `CFAFJS010000015.1` (52,488 bp) with Pyrodigal and HMM-scanning all proteins; GC3 and N-terminal identity of `gene29/30/31`. *Phase 2 (AlphaFold Server, AF3; template-free):* **3 jobs × 5 models = 15 models**, all `useStructureTemplate: false`: (i) **MONO** — `A0A1I2WKQ9` 549–654 (106 aa; seed **270001**); (ii) **COMPLEX** — the 106-aa H2A core + *Xenopus laevis* H2B `P02281` (126 aa) = 232 aa (seed **270002**); (iii) **DECOY** — a **composition-matched shuffled H2A decoy** (106 aa, E1 fixed, amino-acid composition 100 % identical to the true core, 7/106 = 6.6 % identity) + the same Xenopus H2B 126 aa (seed **270003**). All metrics (pTM, ipTM, chain pTM/iPTM, chain-pair PAE minimum and raw-matrix PAE fractions, all-atom and Cα pLDDT, interface contacts ≤4.5 Å, interaction counts, 1KX5 C–D interface concordance, TM-align, Kabsch RMSD) were recomputed from the raw AF3 output in Python. Template-free status was verified (0 `_ma_template` records in 15 model CIFs; no `templates/` directory; `msas/` present; job-request name/seed/sequence/flag checks passed for 3/3 jobs).

**Results.** (1) **Accession status.** `A0A1I2WKQ9` is now **UniProtKB Inactive/DELETED** ("Not part of a reference proteome"; UniParc `UPI0008EF530F`); RefSeq **`WP_090445769.1`** is active and **100 % identical** to the 654-aa AFDB sequence (*Duganella* sp. CF458, taxid 1884368). (2) **Template circularity.** The AFDB v6 model `AF-A0A1I2WKQ9-F1` 549–654 (AFDB pLDDT mean 79.21; global 51.38) was built from **four H2A/macroH2A templates**: **1ID3 C** (HISTONE H2A.1, P04911), **1U35 G** (H2A family/macroH2A, O75367), **5Z23 C** (Histone H2A type 1-B/E, P04908) and **2F8N G** (Core histone macro-H2A.1, O75367). Its TM-align to 1KX5 C (H2A) is **0.811/0.678** (RMSD 2.12 Å, 95 aligned), reproducing the conjecture's 0.81/0.68 — but this is template-driven, not independent evidence. (3) **Sequence and profiles still say H2A.** The 106-aa core is 52/86 = **60.5 %** identical to *Xenopus* H2A P06897 (61.4 % to human H2A P04908; 56.7 % H2A.Z; 35.4 % H2B; 41.3 % H3; 39.1 % H4; 34.4 % archaeal HMf-1); PF00125 Histone 27.8 (gathering 26.4; 567–636) passes marginally; **PF16211 (H2A-C) and PF00808 (HMF) have no hit**; PF13699 eCIS_core 102.2 (57–130). (4) **Contig and cargo.** `CFAFJS010000015.1` is 52,488 bp (GCA_983167995.1, PRJEB73266); its TPA record has **no CDS features** and Pyrodigal calls **35 ORFs, all + strand**. `gene29` (39631–41685, 684 aa), **`gene30` (41761–43821, 686 aa)** and `gene31` (43879–46566, 895 aa) all carry **PF13699** (36.1/36.3/36.3); `gene30` carries **PF00125 at 594–662** (32.1) and a shared N-terminal ~200 aa (63.6/61.5/58.8 % pairwise identity); GC3 is uniform (whole 0.3115; nt 1–593 0.3103; nt 594–686 0.3191). Structural genes re-detect: tube PF19266 166.4 (gene15), baseplate V PF04717 66.4 (gene16), gp25 PF04965 61.5 (gene18), tape measure PF19268 314.0 (gene21), AAA+ PF00004 137.3 (gene07); sheath PF04984 is sub-gathering (26.2 < 31.4); spike (PF19267), eCIS wedge (PF40149) and CIS ATPase (PF30665) profiles are not detected; no tail-fibre profile hit (PF03335/03406/05268/06820). (5) **Template-free MONO (5 models, seed 270001).** pTM **0.70 (5/5)**, has_clash 0.0 (5/5); all-atom pLDDT **82.35–83.30**, Cα pLDDT **87.21–88.14** (m0 87.69). TM-align vs the AFDB 549–654 model **0.792–0.823** (m0 0.792, RMSD 2.16 Å); vs **1KX5 C (H2A) 0.737–0.777 / 0.624–0.653** (m0 0.737/0.624, RMSD 2.56 Å — **−0.074 vs AFDB 0.811**); vs H2B D 0.616–0.648, H4 B 0.570–0.611, H3 A 0.591–0.599. **H2A remains the top fold in 5/5 (+0.089 to +0.161 over the next chain)**. (6) **Template-free COMPLEX (5 models, seed 270002).** ipTM **0.78–0.79**, pTM **0.74–0.75**, chain pTM A 0.72 / B 0.66, has_clash 0.0; **PAE minimum A→B 0.81–0.82 Å, B→A 0.85–0.87 Å** (raw matrix 0.8/0.9); interface PAE over contact pairs mean 1.82–1.98 Å (median 1.1–1.2); **155–161 residue-pair contacts ≤4.5 Å** (interface residues A 52–54, B 59–62; 5/5 core 51 A + 58 B residues, 150 pairs); min heavy-atom 2.49–2.73 Å; 3–5 salt bridges, 5–8 side-chain polar contacts, 7 backbone H-bonds. H2A-core all-atom pLDDT **83.78–84.42** (vs monomer **82.35–83.30**; **+0.48 to +1.63 in 5/5**); Cα 87.91–88.52 (mixed shift +0.83 to −0.23). TM-align: A vs 1KX5 C **0.772–0.783**, B vs 1KX5 D **0.701–0.710**, **AB vs 1KX5 C+D dimer 0.759–0.766 / 0.706–0.712** (RMSD **2.14–2.30 Å**, 189–190 aligned). After sequence mapping, the AF3 interface recovers **45–46 of 55** 1KX5 H2A interface residues and **56–58 of 58** H2B interface residues. (7) **Composition-matched shuffled DECOY (5 models, seed 270003).** ipTM **0.14–0.23**, pTM **0.31–0.36**, PAE minimum **A→B 9.87–12.03 Å / B→A 9.58–11.17 Å**, all-atom pLDDT **A 35.10–39.44 / B 52.48–56.81** (unfolded), TM vs 1KX5 C+D **0.396–0.506 / 0.370–0.473** (RMSD 3.40–4.28 Å), interface PAE mean 16.33–19.50 Å. Separation from the real complex is complete: ipTM gap **+0.55 to +0.65**, pTM +0.38 to +0.44, pLDDT(A) +44.34 to +49.32. However, the unfolded decoy still makes **59–121** non-specific contact pairs ≤4.5 Å (min heavy-atom 1.26–2.48 Å; has_clash 0.0 in 5/5), so **contact count or distance alone cannot decide binding**. (8) **Prior-audit ledger.** 0 dedicated prior audits in the searched public indexes (scoped; not a priority claim).

**Conclusions.** The sequence-level claim holds: a **bona fide H2A-core fold** is fused to a DUF4157 eCIS core in `gene30`. The conjecture's AFDB structure evidence, however, was **circular** (four H2A templates). Removing templates, AF3 still folds the 106-aa core into an H2A-like fold (top hit among histones in 5/5) and — when asked to pair with Xenopus H2B — forms a **confident, canonical H2A–H2B dimer interface** (ipTM 0.78–0.79; PAE min 0.81–0.82 Å; AB–CD TM 0.759–0.766; 82–84 % / 97–100 % of 1KX5 interface residues recovered; pLDDT rises on pairing). A composition-matched shuffled decoy collapses to an unfolded, non-binding state, ruling out composition/charge random sticking as the explanation of the interface. This remains a **hypothesis-generating structural observation**, not evidence of cargo loading, H2B binding in vivo, chromatin action or CIS function: no wet-lab data exist, the decoy is unfolded (a folded non-H2A histone-fold control remains unrun), the models share single seeds, the network can retain parametric memory, and the conjecture's large-scale census numbers were **not reproduced [미확인]**.

**Keywords:** Claude Conjecture #270 · eCIS · DUF4157 · PF13699 · histone H2A · PF00125 · `A0A1I2WKQ9` · `WP_090445769.1` · `CFAFJS010000015.1` · gene30 · AlphaFold DB template circularity · AlphaFold Server · AF3 · template-free · useStructureTemplate · monomer · H2A–H2B dimer · 1KX5 · shuffled decoy · negative control · ipTM · PAE · pLDDT · TM-align

---

### Document information

| Item | Value |
| --- | --- |
| Title | Template-free AlphaFold 3 audit of a deep-sea bacterial CIS histone H2A fusion (Claude Conjecture #270): AFDB template circularity, a 15-model AF3 test (monomer 106 aa, H2A–H2B complex and a composition-matched shuffled decoy), and a scoped prior-audit ledger |
| Author | Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561 |
| Version · resource type | v1.0.0 · Preprint (computational; not peer reviewed; no wet-lab data) |
| DOI | [10.5281/zenodo.25679399](https://doi.org/10.5281/zenodo.25679399) (v1.0.0 Version DOI) · [10.5281/zenodo.25679398](https://doi.org/10.5281/zenodo.25679398) (Concept DOI) |
| Status | Public preprint — GitHub [jacobach5025-blip/cis270-bacterial-h2a-audit](https://github.com/jacobach5025-blip/cis270-bacterial-h2a-audit), Release `v1.0.0` (id 499295372); Zenodo record [25679399](https://zenodo.org/records/25679399) (v1.0.0; Preprint) |
| Update stamp | 업데이트: 2026-12-27 16:45 KST |
| Data date | 2026-12-27 (KST): 3 AF3 jobs × 5 models = **15 models**; UniProt/UniParc/RefSeq; AlphaFold DB v6; RCSB PDB 1KX5; NCBI GenBank `CFAFJS010000015.1`; Pfam HMMs |
| AF3 jobs | MONO seed 270001 (106 aa); COMPLEX seed 270002 (106 + 126 aa); DECOY seed 270003 (shuffled 106 aa + 126 aa); all `useStructureTemplate: false`; 0 template records |
| Licence | Code MIT (`LICENSE`) · manuscript/tables/figures CC BY 4.0 (`LICENSE-DATA`) · AF3-derived data: AlphaFold Server Output Terms of Use (`terms_of_use.md`) |
| Nature | Computational preprint · no wet-lab experiment · not medical advice |

**Version history**

| Version | Date · update stamp | Change |
| --- | --- | --- |
| v1.0.0 | 2026-12-27 · 업데이트: 2026-12-27 16:45 KST | First local build: Phase 1 re-verification (`scripts/00_verify_phase1.py` → `results/phase1_verification.json`); 15-model template-free AF3 analysis, 3 jobs × 5 models, incl. composition-matched shuffled decoy (`scripts/01_analyze_af3_15models.py` → `results/af3_15model_table.csv/.json`, `af3_summary.json`, `verified_numbers.json`); Figures 1–5 (300 dpi PNG + PDF); `MANUSCRIPT.md`, `MANUSCRIPT_KO.pdf`, `README.md`, `CITATION.cff`, `NOTICE.md`, `LICENSE`, `LICENSE-DATA`, `terms_of_use.md`; local git single commit. |

---

## 1. Introduction

### 1.1 What Conjecture #270 claims

Claude Conjecture #270 (Version 1, released 2026-12-17T16:21:40Z; status `conjecture`, Open; page SHA-256 `d1895108…7449`) is titled *"A deep-sea bacterium may load its contractile injection system with a histone H2A fusion protein"* [1]. Its load-bearing claims, restated from the page:

| # | Claim (Conjecture #270, v1) | Numbers quoted |
| --- | --- | --- |
| C1 | A 52.5-kb contig from a deep-sea sediment flavobacterium-like bacterium encodes a contractile injection system (sheath, tube, spike, baseplate, tape measure, ATPase). | 52.5 kb; 35 genes; ERZ23498432 / SAMN12826204 / PRJEB73266 |
| C2 | The last three genes of the cluster are all DUF4157 (PF13699) cargo-domain proteins. | 3 genes at the end |
| C3 | The three proteins share an N-terminal region at 57–65 % identity. | 57–65 % |
| C4 | The middle protein combines the shared N-terminus, an uncharacterised ~360-aa domain and a C-terminal H2A core; the core matches *Xenopus* H2A at 48/85 residues. | 48/85; ~360 aa |
| C5 | GC3 is uniform across the three genes (not contaminating DNA). | 0.31–0.32 |
| C6 | Read pairs bridge every ATPase→core junction; near copies (86–89 % nt identity) sit beside the cluster in a clam-shell sample. | 86–89 % nt |
| C7 | Among 94 relatives, 9 end in an H2A core; classifiable contigs span three phyla (Bacteroidota, Acidobacteriota, Pseudomonadota); GC3 0.32–0.95 matches the rest of the gene. | 94 / 9 / 3 phyla |
| C8 | In a 66,725,340-chain AFDB screen, the only histone among 4,528 DUF4157 C-terminal regions is Duganella `A0A1I2WKQ9`; its 549–654 model resembles H2A. | 66,725,340; 4,528; pLDDT 79; TM 0.81/0.68; 95 aligned |
| C9 | The comparison target is PDB 1KX5 chain C (H2A); `A0A1I2WKQ9` is a 654-aa Duganella protein. | AFDB A0A1I2WKQ9; 1KX5 C |
| C10 | Seven complete cores share 90 % identity at the acidic patch, 69 % at the H2B face, and only 1–7 of 20 H3/H4-contact residues (controls 93 % / 60 % / ≥10). | 90 % / 69 % / 1–7 of 20 |
| C11 | H2B pairing was modelled with ESMFold2; pairing is untested. | ESMFold2; untested |
| C12 | Data: ERZ23498432 / SAMN12826204 / PRJEB73266, Logan SRR/ERR, IMG taxa, Duganella `WP_090445769.1` / `GCF_900113115.1`, 1KX5, AF-A0A1I2WKQ9. | 8 data blocks |

The conjecture itself states: *"Gene position and shared sequence alone do not show that the H2A fusion protein is cargo."* · *"The system's firing is uncertain because the contig lacks a recognizable gene for the target-binding tail fiber."* · *"pairing with H2B is untested."* · *"The screen would miss cargo lacking DUF4157 or a modeled C-terminal region."* [1]

### 1.2 Scope of this audit and the prior-audit ledger

This package is a **local, independent computational audit** of #270. It (i) re-verifies the sequence, domain, locus and profile facts from primary records; (ii) shows that the conjecture's AFDB structure evidence is **circular** (the model used four H2A templates) and that the UniProt accession is now DELETED; (iii) replaces the circular evidence with **template-free AlphaFold 3** models — a 106-aa monomer, a complex with *Xenopus* H2B, and a **composition-matched shuffled H2A decoy** negative control (3 jobs × 5 models = 15 models); and (iv) records a scoped prior-audit ledger. It does **not** reproduce the conjecture's large-scale census (94/9/3, 66.7 M chains / 4,528 screen, 7-core surface, clam copies, read-pair bridging) — those remain **[미확인]** — and it performs **no wet-lab experiment**.

| Source (2026-12-27) | Query / snapshot | Result | Verdict |
| --- | --- | --- | --- |
| Zenodo | "Claude Conjectures" 36-record snapshot (11:40 KST; live API HTTP 403 after 14:40 KST) + #270 keyword search | 0 dedicated #270 audits; only 270-conjecture-wide metadata/workbench records | 0 teams |
| GitHub repo search | `claude conjecture 270`, `conjecture 270`, `genome-gazing 270`, `A0A1I2WKQ9`, `CFAFJS010000015`, `histone H2A contractile injection system`, `bacterial histone H2A fusion`, `eCIS histone`, `H2A eCIS` | 0 on accession/topic queries; "270" hits are whole-270 metadata/translation/workbench repos | 0 teams |
| GitHub issues | `"Claude Conjecture" 270`, `A0A1I2WKQ9`, `contractile injection system histone H2A` | 0 dedicated | 0 teams |
| Europe PMC | `"Claude Conjecture"` = 1 (Liu H. review preprint 10.20944/preprints202612.2314.v1); accession/contig/ERZ = 0; `"histone H2A" AND "contractile injection system"` = 0 | no #270 audit | 0 teams |
| OpenAlex / Crossref | #270-specific and accession queries | 0 dedicated; only 270-wide meta-audits, Liu review, OSF scoring protocol, Pinho leaderboard | 0 teams |
| PostPrint / general web / hub snapshots | `site:postprint.net` #270 queries; general web; EvoMeter (124) and Pinho leaderboard (100) grep | only existing PVC/eCIS biology, grant listings, 270-wide guides | 0 teams |
| X (Twitter) | not searched | — | **[미확인]** |

**Verdict:** no dedicated prior independent audit in the searched public indexes (**0 teams**; scoped statement, **not a priority claim**; X not searched). Whole-270 metadata/translation/workbench audits exist but are not dedicated audits.

---

## 2. Data and Methods

### 2.1 Evidence base

All inputs are public records or computed locally from them (2026-12-27 KST): conjecture page JSON/HTML; UniProt `A0A1I2WKQ9` (Inactive), UniParc `UPI0008EF530F`, NCBI RefSeq `WP_090445769.1` FASTA; AlphaFold DB v6 `AF-A0A1I2WKQ9-F1-model_v6.cif` (609,223 B) and confidence JSON; PDB `1KX5.cif` (nucleosome core particle; chains C/G H2A, D/H H2B, A/E H3, B/F H4); UniProt histone controls P06897 (Xenopus H2A), P04908 (human H2A), P0C0S5 (H2A.Z), P33778 (H2B), P68431 (H3), P62805 (H4), P48781 (HMf-1); Pfam HMMs PF00125, PF16211, PF00808, PF13699 and the CIS-related profile set; NCBI GenBank TPA record `CFAFJS010000015.1` (52,488 bp; GCA_983167995.1, PRJEB73266; BioSample `SAMEA122371820`); NCBI Datasets assembly report; ENA analysis XML `ERZ23498432`. **AF3 outputs** (not redistributed): `af3_h2a_core_monomer/`, `af3_h2a_xenh2b_complex/` and `af3_h2a_shuffled_decoy/` under `research/cis-h2a-270/`.

### 2.2 AlphaFold Server jobs (template-free design, 3 jobs × 5 models = 15 models)

| Job (5 models) | Input file (`inputs/`) | Chains | Seed | useStructure<br/>Template | Output template<br/>records | Run |
| --- | --- | --- | --- | --- | --- | --- |
| **MONO** | `CIS270_duganella_h2a_core_monomer.json` | A = A0A1I2WKQ9 549–654 (**106 aa**) | **270001** | **false** | **0** | yes |
| **COMPLEX** | `CIS270_duganella_h2a_core_xenh2b_complex.json` | A = 106 aa + B = *Xenopus* H2B P02281 (**126 aa**) = 232 aa | **270002** | **false** | **0** | yes |
| **DECOY** | `CIS270_h2a_shuffled_xenh2b_decoy.json` | A = composition-matched shuffled H2A decoy (**106 aa**; E1 fixed; same composition; 7/106 = 6.6 % identity) + B = same Xenopus H2B (126 aa) | **270003** | **false** | **0** | yes |
| *(prepared, not run)* | `CIS270_duganella_full_length_monomer.json` (not in this package) | A = A0A1I2WKQ9 1–654 | — | false | — | no |
| *(prepared, not run)* | `CIS270_sediment_gene30_full_length_monomer.json` (not in this package) | A = sediment gene30 1–686 | — | false | — | no |

*Design rationale.* The AFDB template problem (§3.2) was established first, so every proteinChain in the three executed jobs has `"useStructureTemplate": false` (dialect `alphafoldserver`, version 3). **MONO** re-folds the exact 106-aa region used by conjecture Fig. 2 without any template. **COMPLEX** asks whether the core can pair with H2B to form the canonical dimer. **DECOY** is a negative control with the same amino-acid composition, E1 fixed, and only 6.6 % positional identity, paired with the same H2B. `useStructureTemplate: false` blocks *input* templates only: AF3 still builds and uses MSAs (`msas/` present in all three jobs), and the weights may retain parametric memory.

### 2.3 AlphaFold DB template-circularity audit

The `_ma_template_details` and `_ma_template_ref_db_details` loops of `AF-A0A1I2WKQ9-F1-model_v6.cif` were parsed directly. The 15 AF3 model CIFs were searched for `_ma_template*` records (0 lines each) and for a `templates/` directory (absent). AFDB pLDDT means were computed from the confidence JSON. TM-align (tmtools 0.3.0, observed Cα) was run for AFDB 549–654 against all eight 1KX5 chains and, separately, for every AF3 model (§2.4).

### 2.4 Metric definitions (recomputed from raw AF3 outputs; `scripts/01_analyze_af3_15models.py`)

| Quantity | Definition |
| --- | --- |
| pTM, ipTM, ranking_score, has_clash, fraction_disordered, chain_ptm, chain_iptm, chain_pair_iptm, chain_pair_pae_min | verbatim from `summary_confidences_*.json` |
| cross-chain PAE minimum | `chain_pair_pae_min[0][1]` (A→B) and `[1][0]` (B→A); raw full-data PAE matrix (rounded to 0.1 Å in the JSON) checked and its directional block minimum reported separately; location (residue pair) recorded |
| cross-chain PAE distribution | median and fractions <5, <10, <20 Å over the directional 106×126 block |
| interface PAE | mean/median/min/max of the PAE sub-matrix (both directions) over residue pairs in heavy-atom contact (≤4.5 Å) in that model |
| pLDDT | mmCIF `B_iso_or_equiv`: BOTH **all-atom mean** (every heavy atom) and **Cα mean**; comparisons are only made within the same convention (all-atom vs all-atom, Cα vs Cα) |
| contact residue / residue pair | any heavy atom ≤4.5 Å to the partner chain / pair (resA, resB) with minimum heavy-atom distance ≤4.5 Å |
| min heavy-atom / min backbone distance | smallest inter-chain heavy-atom distance; smallest distance using N, CA, C, O only |
| side-chain polar / salt bridge / backbone H-bond | side-chain N/O pair ≤3.5 Å / oppositely charged side-chain groups (Asp,Glu O vs Arg,Lys,His N) ≤4.0 Å / inter-chain backbone N/O ≤3.5 Å |
| 1KX5 C–D crystal interface | chains C (H2A) and D (H2B), auth_asym_id; residue with any heavy atom ≤4.5 Å to the partner; 55 C + 58 D residues, 152 pairs; concordance after global BLOSUM62 mapping (model→1KX5) |
| TM-align | tmtools on observed Cα: MONO vs AFDB 549–654 and all eight 1KX5 chains; COMPLEX/DECOY A vs C, B vs D, concatenated AB vs C+D (106+126 vs 128+122); query-normalised and target-normalised |
| Kabsch Cα RMSD | SVD fit (no reflection), 5×5 model pairs within a job; monomer vs complex chain A; complex 5/5 core-interface residues |
| pLDDT shift | complex chain A minus monomer (same convention), per model |

### 2.5 Statistical treatment and reproducibility

n = 5 models per job; the five models of a job come from **one seed** and are **not independent replicates**. Ranges (min–max) and means are descriptive only; no p-values are reported. Reproduction: `python3 scripts/00_verify_phase1.py` → `results/phase1_verification.json`; `python3 scripts/01_analyze_af3_15models.py` → `results/af3_15model_table.csv/.json`, `af3_summary.json`, `verified_numbers.json`; `scripts/02–06` → Figures 1–5; `scripts/07_build_ko_pdf.py` → `MANUSCRIPT_KO.pdf`. SHA-256 of the generated tables is recorded in `results/verified_numbers.json`. Raw AF3 outputs remain only in `research/cis-h2a-270/`.

---

## 3. Results

### 3.1 Phase 1 re-verification — accession, contig, cargo domain and sequence profile

**Accession.** UniProtKB `A0A1I2WKQ9` is **Inactive** with `inactiveReason: DELETED` ("Not part of a reference proteome"); UniParc `UPI0008EF530F`; RefSeq **`WP_090445769.1`** (Duganella sp. CF458, taxid 1884368) is active, 654 aa, and **100 % identical** to the AFDB sequence (SHA-256 `ffb5c870…5a1b0`). The 106-aa core 549–654: `EANLADPAPPPPAAVATRSARAGLVFPVGRLHRRLGAHTGVRVQPGAAVYLGGVMEYLTAELLELAGNEVAFDQRQRIDPSHLRKALYGDEELRDLLEDVLNKQDQ` (SHA-256 `ad8ce010…65c08f`).

**Contig and gene calling.** `CFAFJS010000015.1` = **52,488 bp** (GCA_983167995.1; PRJEB73266; TPA BioSample `SAMEA122371820`); the TPA GenBank record has **0 CDS features**; Pyrodigal 3.7.1 meta calls **35 ORFs, all on the + strand**.

| Gene | Coordinates (+) | aa | HMM hits (score; gathering) | Interpretation |
| --- | --- | ---: | --- | --- |
| gene07 | 8,810–12,424 | 1,204 | PF00004 AAA 137.3 (2 domains 689–819, 969–1096); PF07728 34.4; PF13401 35.8; PF13604 30.7 | AAA+ ATPase candidate (eCIS PF30665 not detected) |
| gene11 | 15,309–16,892 | 527 | PF04984 Phage_sheath_1 26.2 (**below gathering 31.4**) | weak sheath candidate (sub-gathering) |
| gene15 | 18,038–18,718 | 226 | PF19266 CIS_tube **166.4** (5–158) | tube — clear |
| gene16 | 18,715–20,511 | 598 | PF04717 Phage_base_V **66.4** (375–449) | baseplate V — clear |
| gene18 | 20,819–21,244 | 141 | PF04965 GPW_gp25 **61.5** (32–121) | baseplate wedge gp25-like — clear |
| gene21 | 27,782–31,924 | 1,380 | PF19268 CIS_TMP **314.0** (6–300; 993–1378) | tape measure — clear |
| **gene29** | 39,631–41,685 | 684 | **PF13699 eCIS_core 36.1** (67–132) | cargo 1 |
| **gene30** | 41,761–43,821 | **686** | **PF13699 36.3** (73–138); **PF00125 Histone 32.1** (**594–662**) | **H2A-fusion cargo 2** |
| **gene31** | 43,879–46,566 | 895 | **PF13699 36.3** (77–142) | cargo 3 |

PF13699 is the former DUF4157 eCIS-core profile. **Spike (PF19267), eCIS-specific wedge (PF40149) and CIS ATPase (PF30665) profiles were not detected**, and no tail-fibre profile (PF03335, PF03406, PF05268, PF06820) hits (E ≤ 1.0) — consistent with the conjecture's own statement that the contig lacks a recognizable tail fibre. Three-cargo **N-terminal 200-aa pairwise identity: gene29–30 63.6 %, gene29–31 61.5 %, gene30–31 58.8 %** (range 58.8–63.6 %, matching the quoted 57–65 %). **gene30 GC3: whole 0.3115; nt 1–593 0.3103; nt 594–686 0.3191.** No canonical Sec-type signal-peptide hydrophobicity core (Kyte–Doolittle heuristic only: max 7-aa window in first 50 aa = 1.43 / 0.89 / 1.09 for gene29/30/31).

**Sequence profile of the H2A core (106 aa).** BLOSUM62-local identity: *Xenopus* H2A P06897 **52/86 = 60.5 %** (score 223.5; the conjecture's 48/85 = 56.5 % differs by alignment parameters); human H2A P04908 **51/83 = 61.4 %**; human H2A.Z P0C0S5 51/90 = 56.7 %; H2B P33778 35.4 %; H3 P68431 41.3 %; H4 P62805 39.1 %; archaeal HMf-1 34.4 %. Pfam HMM: **PF00125 Histone 27.8** (gathering 26.4; domain 567–636; ≥60 bits for true H2A/H2B/H3 controls) — passes only marginally; **PF16211 Histone_H2A_C: no hit** (Xenopus H2A 73.1; 92–125) — the C-terminal docking domain is absent, consistent with the conjecture's "H2A 107–128 no counterpart"; **PF00808 CBFD_NFYB_HMF: no hit** (HMf-1 77.5) — not an archaeal HMF/NF-Y histone; **PF13699 eCIS_core 102.2** (57–130, 146–162, 298–316). UniParc domain annotations include PANTHER PTHR23430 (Histone H2A), PROSITE PS00046, CDD cd00074, PRINTS PR00620, SMART SM00414 and SUPFAM SSF47113. **Verdict: genuine H2A-lineage histone-fold core (H2A, not HMF-like), but PF00125 alone is not H2A-specific.**

### 3.2 AlphaFold DB `A0A1I2WKQ9` v6 is a template-based, circular structure model

| Model set | `_ma_template_details` records | Templates | useStructure<br/>Template | templates/<br/>directory |
| --- | ---: | --- | --- | --- |
| AFDB `AF-A0A1I2WKQ9-F1` v6 (global pLDDT 51.38; 549–654 mean 79.21) | **4** | **1ID3 C** (HISTONE H2A.1, P04911); **1U35 G** (H2A family/macroH2A, O75367); **5Z23 C** (Histone H2A type 1-B/E, P04908); **2F8N G** (Core histone macro-H2A.1, O75367) | (AFDB pipeline) | — |
| AF3 MONO (5 models) | **0** | none | **false** | 0 |
| AF3 COMPLEX (5 models) | **0** | none | **false** | 0 |
| AF3 DECOY (5 models) | **0** | none | **false** | 0 |

All four AFDB templates are H2A/macroH2A chains from nucleosome structures. The AFDB model's TM-align to 1KX5 chain C is **0.811/0.678** (RMSD 2.12 Å, 95 aligned; 1KX5 G 0.824/0.688; H2B D 0.619/0.554; H3 A 0.572/0.464; H4 B 0.581/0.598) — matching the conjecture's 0.81/0.68/95, but **template-driven**. The pLDDT profile is low across the N-terminus (1–548 mean 45.99; 200–500 mean 39.95) and high only in the H2A core (549–654 mean 79.21; 557–654 82.63).

### 3.3 Template-free AF3 MONO — the 106-aa core folds as an H2A-like fold without any H2A template

5 models, seed 270001 (106 aa; GAS 0.0; no clash 5/5; fraction_disordered 0.19–0.28; ranking_score 0.80–0.84; chain-pair PAE min 0.76):

- **Confidence:** pTM **0.70 (5/5)**; all-atom pLDDT **82.35–83.30**; Cα pLDDT **87.21–88.14** (m0 87.69).
- **vs AFDB 549–654 (same 106 aa):** TM **0.792–0.823** (m0 0.792, RMSD 2.16 Å, 100 aligned) — the template-free model reproduces the AFDB fold.
- **vs 1KX5 histone chains (query-normalised TM, min–max over 5 models):**

| 1KX5 chain | Class | TM (query) | TM (target) | RMSD (Å) | aligned |
| --- | --- | --- | --- | --- | --- |
| **C** | **H2A** | **0.737–0.777** | **0.624–0.653** | 1.74–2.56 | 92–95 |
| G | H2A | 0.742–0.773 | — | — | — |
| D | H2B | 0.616–0.648 | — | — | — |
| H | H2B | 0.615–0.660 | — | — | — |
| A / E | H3 | 0.591–0.599 / 0.590–0.598 | — | — | — |
| B / F | H4 | 0.570–0.611 / 0.559–0.577 | — | — | — |

**H2A (chain C) is the top hit in 5/5 models; the gap over the next chain (H2B D) is +0.089 to +0.161.** The template-free TM to 1KX5 C (m0 0.737) is **−0.074 below the template-based AFDB value (0.811)** (range −0.074 to −0.034) — removing the template reduces the H2A likeness somewhat, but the fold persists (Fig. 2).

### 3.4 Template-free AF3 COMPLEX — a confident, canonical H2A-core–H2B dimer interface

5 models, seed 270002 (106 + 126 = 232 aa):

- **Confidence:** ipTM **0.78–0.79**, pTM **0.74–0.75**, chain pTM A 0.72 / B 0.66, chain-pair iPTM A–B 0.78–0.79, ranking_score 0.92–0.94, has_clash 0.0 (5/5), fraction_disordered 0.29–0.31.
- **PAE:** summary **A→B 0.81–0.82 Å; B→A 0.85–0.87 Å** (raw matrix 0.8 / 0.9); median cross-chain PAE A→B 6.2–6.4 Å with 45–46 % of the 106×126 pairs <5 Å, 57 % <10 Å, 66 % <20 Å; interface PAE over contact pairs mean **1.82–1.98 Å** (median 1.1–1.2); contact probability at contact pairs mean 0.78–0.79, max 1.0. Minimum-PAE pairs: A49–B118 in 4/5 (A50–B115 in m4) and B42–A59 in 5/5.
- **pLDDT (same-convention):** all-atom **A 83.78–84.42** / **B 76.18–76.50** / all 79.63–80.10; Cα A 87.91–88.52 / B 79.79–80.06 / all 83.50–83.93. Adding H2B raises the H2A-core all-atom pLDDT by **+0.48 to +1.63 in 5/5 models** vs MONO; the Cα shift is mixed (+0.83 to −0.23).
- **Interface (≤4.5 Å heavy atom):** **155–161 residue-pair contacts**; interface residues **A 52–54, B 59–62**; 5/5 core **51 A + 58 B residues, 150 pairs**; min heavy-atom 2.49–2.73 Å; min backbone 2.69–2.75 Å; salt bridges 3–5, side-chain polar contacts 5–8, backbone H-bonds 7 (5/5).
- **Fold match:** TM A vs 1KX5 C **0.772–0.783** (target norm. 0.650–0.658; RMSD 1.68–2.17 Å); B vs 1KX5 D **0.701–0.710** (target 0.723–0.733; RMSD 1.15–1.43 Å); **AB vs 1KX5 C+D 0.759–0.766 / 0.706–0.712** (RMSD **2.14–2.30 Å**, 189–190 aligned). After global BLOSUM62 mapping (A vs C 50/105 identical; B vs D 121/122), the AF3 interface recovers **45–46 of 55** 1KX5 C-interface residues and **56–58 of 58** 1KX5 D-interface residues.
- **Model-to-model:** Kabsch Cα RMSD over 232 Cα 1.552–4.416 Å; chain A 0.363–1.801 Å; chain B 1.749–4.069 Å; the 5/5 core interface A residues 0.087–0.240 Å (rigid core, flexible termini).

### 3.5 Composition-matched shuffled H2A DECOY — a negative control that collapses

5 models, seed 270003: chain A = shuffled H2A (106 aa; same composition as the true core; E1 fixed; 7/106 = 6.6 % identity) + the same Xenopus H2B (126 aa).

- **Confidence:** ipTM **0.14–0.23**, pTM **0.31–0.36**, chain pTM A 0.23–0.25 / B 0.40–0.45, chain-pair iPTM A–B 0.14–0.23, ranking 0.34–0.43, has_clash 0.0 (5/5), fraction_disordered 0.28–0.42.
- **PAE:** summary **A→B 9.87–12.03 Å; B→A 9.58–11.17 Å** (raw matrix 9.9–12.0 / 9.6–11.2); median cross-chain PAE 24.9–26.4 Å; 0 % of pairs <5 Å; interface PAE mean 16.33–19.50 Å (median 16.0–20.05); contact probability at pairs mean 0.05–0.14, max 0.27–0.36.
- **pLDDT:** all-atom **A 35.10–39.44** (unfolded) / B 52.48–56.81 / all 44.59–48.93; Cα A 37.60–42.30 / B 55.94–60.41.
- **Fold match:** AB vs 1KX5 C+D **0.396–0.506 / 0.370–0.473** (RMSD 3.40–4.28 Å, 110–152 aligned); A vs 1KX5 C 0.284–0.340; B vs 1KX5 D 0.570–0.658.
- **Contacts:** **59–121** residue pairs ≤4.5 Å (interface residues A 34–55, B 35–53); min heavy-atom 1.26–2.48 Å (sub-2 Å in 3/5 models despite `has_clash` 0.0); min backbone 2.48–4.51 Å; 1–4 salt bridges, 2–9 side-chain polar contacts, 0–3 backbone H-bonds.

**Separation from the real complex (5/5 non-overlapping):** ipTM gap **+0.55 to +0.65** (complex 0.78–0.79 vs decoy 0.14–0.23); pTM gap +0.38 to +0.44; PAE minimum 0.81–0.87 Å vs 9.58–12.03 Å; all-atom pLDDT(A) 83.78–84.42 vs 35.10–39.44 (+44.34 to +49.32); AB–CD TM gap +0.253 to +0.370. **Caveat:** the unfolded decoy still makes 59–121 non-specific contact pairs — so **contact count or distance alone would mislead**; the discriminating signals are ipTM/pTM, PAE, pLDDT and fold TM. Because the decoy is unfolded, it is a composition/charge-random-sticking control, **not** a folded non-H2A histone-fold control (H3/H4/bacterial histone), which remains unrun.

### 3.6 What the 15 models do and do not establish

**Supported (computational):** the 106-aa H2A core folds into an H2A-like fold without any template (top histone-class hit 5/5); the H2A:H2B complex forms the canonical H2A–H2B dimer interface with high confidence; the shuffled decoy removes the interface. **Not established:** cargo loading into a CIS particle, H2B pairing in the bacterium, chromatin binding/compaction, particle firing, or any in vivo function. AF3 confidence is not affinity; the weights may still remember H2A folds; single seed; large-scale census numbers **[미확인]**.

---

## 4. Discussion

1. **The sequence claim survives; the AFDB structure argument does not (as independent evidence).** The sequence/profile evidence already identifies a genuine H2A core (60.5 % identity to Xenopus H2A; PF00125 27.8; PF16211/PF00808 absent; UniParc H2A annotations). The conjecture's Fig. 2 AFDB TM of 0.81 was obtained from a model built on four H2A templates — circular. The template-free AF3 monomer still folds as H2A (TM 0.737–0.777 to 1KX5 C; top over H2B/H3/H4 in 5/5), which replaces the circular evidence with a stronger, albeit still parametric-memory-limited, result.
2. **The H2A–H2B interface is the most informative new observation.** With Xenopus H2B, AF3 produces a high-confidence dimer (ipTM 0.78–0.79; PAE min 0.81–0.82 Å; AB–CD TM 0.759–0.766; 82–84 % / 97–100 % of 1KX5 interface residues recovered; pLDDT rises on pairing). This is the structural counterpart of the conjecture's untested claim (C11) that the H2B face is retained. It suggests the H2A core is structurally competent to engage H2B, but it does not show that it does so in the bacterial cell.
3. **The decoy shows the signal is sequence-specific, not composition-driven — with a caveat.** A composition-matched shuffle collapses (ipTM 0.14–0.23; pLDDT(A) 35–39; unfolded) and loses the interface. Yet the unfolded chains still make 59–121 non-specific contacts, underscoring that contact counts alone are not evidence of binding. A folded non-H2A histone-fold control would sharpen the specificity statement.
4. **What a decisive test would be.** Biochemical: recombinant gene30 (or its H2A core) + H2B binding (SEC, ITC/SPR), histone-fold stability (CD), cargo loading into a CIS particle (e.g., by N-terminal signal / secretion assays) and chromatin binding. Structural: crystal/cryo-EM of the H2A-core:H2B dimer; AF3 model of the full-length gene30 fusion (prepared input, not run); multiple independent seeds; folded non-H2A histone-fold decoy; further, the conjecture's large-scale screens (94/9/3; 4,528 chains; 7-core surface) should be re-run with public code.

---

## 5. Limitations

1. **No wet-lab data.** In vitro and in vivo CIS cargo loading, H2B binding, chromatin function and particle firing are **untested**.
2. **AF3 confidence is not biology.** pTM/ipTM/pLDDT/PAE are confidence scores, not affinities or energies.
3. **Parametric memory.** `useStructureTemplate: false` blocks input templates only (0 template records; no `templates/`); AF3 uses MSAs and the weights may retain histone-fold memory.
4. **Negative control is unfolded.** The shuffled decoy rules out composition/charge random sticking but is **not** a folded non-H2A histone-fold control (H3/H4/bacterial histone); that control remains unrun.
5. **Single seed.** Each job's five models share one seed (270001, 270002, 270003) and are not independent replicates.
6. **Only the core was modelled.** Full-length `A0A1I2WKQ9` (654 aa) and full-length sediment `gene30` (686 aa) inputs were prepared but not run; cargo loading involves the N-terminal eCIS-core + uncharacterised region, not only the H2A core.
7. **Conjecture statistics not reproduced [미확인].** 94 relatives / 9 H2A cores / 3 phyla; 66,725,340-chain / 4,528-region AFDB screen; 7-core acidic patch 90 % / H2B face 69 % / H3–H4 contact counts; clam-shell 86–89 % copies and read-pair bridging; ESMFold2 H2B pairing — none were re-derived here.
8. **Profile incompleteness.** Spike (PF19267), eCIS wedge (PF40149) and CIS ATPase (PF30665) profiles are not detected; sheath PF04984 is sub-gathering; the P-loop ATPase gene07 is a generic AAA+ call.
9. **Scoped prior-audit statement.** "0 teams" is limited to the searched public indexes on 2026-12-27; X was not searched; not a priority claim.
10. **Not medical or agricultural advice.**

---

## 6. Conclusion

Conjecture #270 identifies a genuine H2A-core fusion cargo in a deep-sea CIS locus (`gene30`, 686 aa; PF13699 73–138 + PF00125 594–662; 52,488-bp contig; 35 ORFs). However, its published structure evidence — AFDB v6 `A0A1I2WKQ9` TM 0.81 to H2A — is **circular**, because the model used four H2A/macroH2A templates (1ID3 C, 1U35 G, 5Z23 C, 2F8N G), and the UniProt accession is now DELETED (RefSeq `WP_090445769.1` is active and identical). In a template-free 15-model AF3 test: the 106-aa core folds as H2A (TM 0.737–0.777 to 1KX5 C; top over H2B/H3/H4 in 5/5); paired with Xenopus H2B it forms the canonical H2A–H2B interface (ipTM 0.78–0.79; PAE min 0.81–0.82 Å; AB–CD TM 0.759–0.766; 82–84 %/97–100 % of crystal interface residues; pLDDT rises +0.48 to +1.63); and a composition-matched shuffled decoy collapses (ipTM 0.14–0.23; pLDDT 35–39; PAE min 9.6–12.0 Å) while still showing that contact counts alone mislead (59–121 spurious contacts). This is a **hypothesis-generating structural result**, not proof of cargo loading, H2B engagement or chromatin action. Decisive tests are experimental: H2B binding, histone-fold stability, cargo loading and chromatin assays, plus structural determination and a folded non-H2A histone-fold control.

---

## References

1. Anthropic. Claude Conjectures — Conjecture #270: *A deep-sea bacterium may load its contractile injection system with a histone H2A fusion protein*. Version 1, 2026-12-17T16:21:40Z (status `conjecture`/Open; `content_sha256 d18951086a9534d358b17b915ca0f70fcd14eddf8db51175dedfdd4c8c8a7449`). <https://conjectures.claude.com/genome-gazing/270>
2. UniProt Consortium. UniProtKB entry A0A1I2WKQ9 (Inactive/DELETED), UniParc UPI0008EF530F, and NCBI RefSeq WP_090445769.1 (Duganella sp. CF458, taxid 1884368, 654 aa).
3. Varadi M et al. AlphaFold Protein Structure Database in 2024. Nucleic Acids Res 52, D368–D375 (2024). Entry AF-A0A1I2WKQ9-F1-model_v6.
4. Abramson J et al. Accurate structure prediction of biomolecular interactions with AlphaFold 3. Nature 630, 493–500 (2024). AlphaFold Server: <https://alphafoldserver.com>
5. Luger K, Mäder AW, Richmond RK, Sargent DF, Richmond TJ. Crystal structure of the nucleosome core particle at 2.8 Å resolution. Nature 389, 251–260 (1997). PDB 1KX5 (chains C/G H2A, D/H H2B, A/E H3, B/F H4; auth_asym_id).
6. Mistry J et al. Pfam: The protein families database in 2021. Nucleic Acids Res 49, D412–D419 (2021). PF00125 (Histone), PF16211 (Histone_H2A_C), PF00808 (CBFD_NFYB_HMF), PF13699 (eCIS_core; formerly DUF4157), PF00004, PF04717, PF04965, PF04984, PF19266, PF19268.
7. Zhang Y, Skolnick J. TM-align: a protein structure alignment algorithm based on the TM-score. Nucleic Acids Res 33, 2302–2309 (2005). Implementation: tmtools 0.3.0.
8. Hyatt D et al. Gene calling with Pyrodigal (pyrodigal 3.7.1, meta mode); pyhmmer (HMMER3 bindings).
9. NCBI GenBank TPA record CFAFJS010000015.1 (52,488 bp; assembly GCA_983167995.1; BioProject PRJEB73266; BioSample SAMEA122371820); ENA analysis ERZ23498432.
10. Rosenthal MA et al. Candidate data for contractile injection systems (eCIS) and DUF4157 — as cited in Conjecture #270 reference list [1].
11. Liu H. From 270 Claude Conjectures to Eight Questions for Cancer Genetics. Preprint 10.20944/preprints202612.2314.v1 (2026) — whole-270 review, not a #270 audit.
12. AlphaFold Server Output Terms of Use. <https://alphafoldserver.com/output-terms> (`terms_of_use.md`).
13. Phase 1 audit: `research/cis-h2a-270/phase1-audit-2026-12-27.md` (2026-12-27 14:54 KST); key numbers re-derived in this package by `scripts/00_verify_phase1.py`.

---

## Appendix A — Per-model table (15 models; `results/af3_15model_table.csv`)

| Job | m | Seed | ipTM | pTM | pTM A/B | A–B ipTM | PAE A→B | PAE B→A | all-atom pLDDT all / A / B | Cα pLDDT A | pairs ≤4.5 Å | res A / B | TM AB–CD q/t |
| --- | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: | --- | ---: | ---: | --- | --- |
| MONO | 0 | 270001 | — | 0.70 | 0.70/— | — | — | — | 82.79 / 82.79 / — | 87.69 | — | — | — |
| MONO | 1 | 270001 | — | 0.70 | 0.70/— | — | — | — | 82.35 / 82.35 / — | 87.21 | — | — | — |
| MONO | 2 | 270001 | — | 0.70 | 0.70/— | — | — | — | 82.36 / 82.36 / — | 87.30 | — | — | — |
| MONO | 3 | 270001 | — | 0.70 | 0.70/— | — | — | — | 82.82 / 82.82 / — | 87.76 | — | — | — |
| MONO | 4 | 270001 | — | 0.70 | 0.70/— | — | — | — | 83.30 / 83.30 / — | 88.14 | — | — | — |
| COMPLEX | 0 | 270002 | 0.79 | 0.75 | 0.72/0.66 | 0.79 | 0.81 | 0.85 | 80.10 / 84.42 / 76.50 | 88.52 | 155 | 52 / 60 | 0.761/0.708 |
| COMPLEX | 1 | 270002 | 0.79 | 0.74 | 0.72/0.66 | 0.79 | 0.81 | 0.86 | 79.72 / 83.91 / 76.24 | 88.02 | 161 | 53 / 62 | 0.759/0.706 |
| COMPLEX | 2 | 270002 | 0.78 | 0.74 | 0.72/0.66 | 0.78 | 0.81 | 0.86 | 79.70 / 83.88 / 76.22 | 87.93 | 157 | 54 / 59 | 0.766/0.712 |
| COMPLEX | 3 | 270002 | 0.79 | 0.74 | 0.72/0.66 | 0.79 | 0.82 | 0.87 | 79.77 / 83.98 / 76.28 | 88.10 | 159 | 53 / 62 | 0.761/0.708 |
| COMPLEX | 4 | 270002 | 0.78 | 0.74 | 0.72/0.66 | 0.78 | 0.82 | 0.86 | 79.63 / 83.78 / 76.18 | 87.91 | 157 | 52 / 60 | 0.762/0.709 |
| DECOY | 0 | 270003 | 0.23 | 0.36 | 0.23/0.45 | 0.23 | 9.87 | 9.82 | 48.93 / 39.44 / 56.81 | 42.30 | 80 | 41 / 40 | 0.429/0.402 |
| DECOY | 1 | 270003 | 0.18 | 0.34 | 0.23/0.42 | 0.18 | 10.49 | 9.58 | 46.14 / 36.75 / 53.93 | 39.48 | 101 | 53 / 51 | 0.396/0.370 |
| DECOY | 2 | 270003 | 0.14 | 0.31 | 0.23/0.40 | 0.14 | 11.97 | 11.17 | 44.59 / 35.10 / 52.48 | 37.60 | 121 | 55 / 53 | 0.500/0.469 |
| DECOY | 3 | 270003 | 0.15 | 0.33 | 0.24/0.42 | 0.15 | 12.03 | 10.26 | 46.19 / 36.24 / 54.45 | 38.92 | 59 | 34 / 35 | 0.450/0.421 |
| DECOY | 4 | 270003 | 0.17 | 0.33 | 0.25/0.41 | 0.17 | 10.70 | 10.66 | 46.04 / 35.75 / 54.59 | 38.22 | 115 | 50 / 50 | 0.506/0.473 |

*All values recomputed from raw AF3 output by `scripts/01_analyze_af3_15models.py`; full metrics (Cα pLDDT, min distances, salt bridges, interface PAE, Kabsch RMSD, TM vs individual 1KX5 chains) are in `results/af3_15model_table.csv/.json` and `results/af3_summary.json`.*

---

## Appendix B — Claim-by-claim verdict

| # | Claim (source) | This audit's evidence | Verdict |
| --- | --- | --- | --- |
| 1 | 52.5-kb contig encodes a CIS (C1) | CFAFJS010000015.1 52,488 bp; 35 Pyrodigal ORFs (+); tube PF19266 166.4, baseplate V 66.4, gp25 61.5, TMP 314.0, AAA+ 137.3; sheath 26.2 sub-gathering; spike/wedge/CIS-ATPase not detected; no tail fibre | **Mostly supported** (some CIS components only weak/absent) |
| 2 | 3 tandem DUF4157 cargo genes (C2) | gene29/30/31 all PF13699 (36.1/36.3/36.3), 684/686/895 aa | **Supported** |
| 3 | 57–65 % N-terminal identity (C3) | First 200 aa: 63.6 / 61.5 / 58.8 % | **Supported** |
| 4 | Middle protein has H2A core; 48/85 to Xenopus H2A (C4) | gene30 PF00125 594–662; 52/86 = 60.5 % (BLOSUM62 local); PF13699 73–138 | **Supported** (alignment-parameter difference) |
| 5 | Uniform GC3 (C5) | 0.3115 whole; 0.3103 / 0.3191 segments | **Supported** |
| 6 | Read-pair bridging; clam copies 86–89 % (C6) | Not re-run | **[미확인]** |
| 7 | 94 relatives / 9 H2A cores / 3 phyla; GC3 0.32–0.95 (C7) | Not re-run | **[미확인]** |
| 8 | AFDB 66.7 M / 4,528 screen; 549–654 TM 0.81 to H2A (C8) | TM 0.811/0.678, 95 aligned reproduced — but AFDB model used **four H2A templates** (1ID3 C, 1U35 G, 5Z23 C, 2F8N G): **circular**; 66.7 M screen not re-run | **Circular evidence**; screen **[미확인]** |
| 9 | Comparison to 1KX5 C; A0A1I2WKQ9 is 654 aa (C9) | 1KX5 C = Xenopus H2A.1 (P06897); 654 aa AFDB exists; **UniProt entry Inactive/DELETED**; RefSeq WP_090445769.1 active 100 % identical | **Supported with accession-status correction** |
| 10 | 7-core acidic patch 90 % / H2B face 69 % / H3–H4 contact 1–7 of 20 (C10) | Not re-run | **[미확인]** |
| 11 | H2B pairing modelled (ESMFold2), untested (C11) | Template-free AF3 with Xenopus H2B: ipTM 0.78–0.79; PAE min 0.81–0.82 Å; AB–CD TM 0.759–0.766; 45–46/55 & 56–58/58 1KX5 interface residues; +0.48 to +1.63 pLDDT; shuffled decoy collapses (ipTM 0.14–0.23) | **Structurally supported (computational)**; not wet-lab binding |
| 12 | "0 prior audits" | 0 dedicated prior audits in searched public indexes (X not searched) | **Scoped statement only** (not a priority claim) |
| 13 | Template-free H2A fold (this audit) | 106-aa MONO TM 0.737–0.777 to 1KX5 C, top over H2B/H3/H4 in 5/5; vs AFDB 0.792–0.823; −0.074 vs template-based 0.811 | **Supported (computational)** — parametric memory remains |

---

## Appendix C — Package files and checksums

| Path | Content |
| --- | --- |
| `MANUSCRIPT.md` · `MANUSCRIPT_KO.pdf` | English manuscript · Korean manuscript PDF |
| `README.md` · `CITATION.cff` · `NOTICE.md` · `LICENSE` · `LICENSE-DATA` · `terms_of_use.md` | Package metadata, citation, attribution/AI notice, licences, AF3 terms |
| `inputs/` | 3 executed AF3 job JSONs (MONO, COMPLEX, DECOY) · `CIS270_sequences_verified.fasta` · `CIS270_sequence_metadata.json` · `AF3_INPUT_MANIFEST.json` · `README_inputs.md` |
| `scripts/00_verify_phase1.py` | Phase 1 re-verification (accession, AFDB templates, TM-align, HMM, contig, template-free checks, decoy sequence) → `results/phase1_verification.json`, `phase1_contig_genes.tsv` |
| `scripts/01_analyze_af3_15models.py` | All 15-model metrics (MONO, COMPLEX, DECOY) → `results/af3_15model_table.csv/.json`, `af3_summary.json`, `verified_numbers.json` |
| `scripts/02`–`06` | Figures 1–5 (300 dpi PNG + PDF) |
| `scripts/07_build_ko_pdf.py` | Builds `MANUSCRIPT_KO.pdf` |
| `scripts/README.md` · `requirements.txt` | Script notes · dependencies |
| `results/` | Tables, summaries, verified numbers (SHA-256 recorded), Phase 1 re-verification JSON, contig gene table |
| `figures/` | `fig1_af3_template_free_15models`, `fig2_fold_comparison_tm_and_plddt`, `fig3_h2a_core_h2b_interface`, `fig4_template_circularity_and_locus`, `fig5_shuffled_decoy_negative_control` (`.png` 300 dpi + `.pdf`) |

Raw AF3 outputs (mmCIF, full-data JSON, PAE matrices, MSAs) are **not** redistributed (AlphaFold Server Output Terms of Use); the analysis scripts default to `../../../research/cis-h2a-270` (`--research-root` to override).

**업데이트: 2026-12-27 16:45 KST** · v1.0.0 · published preprint · Version DOI 10.5281/zenodo.25679399 (Concept DOI 10.5281/zenodo.25679398) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561
