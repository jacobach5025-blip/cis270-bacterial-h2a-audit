# NOTICE — provenance, attribution, terms and scope

**업데이트: 2026-12-27 16:45 KST** · **Version 1.0.0 — published (Release v1.0.0 · Zenodo record 25679399)** · Author: **Gilboda (@gilboda1), Ph.D.** · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)
**Status:** public preprint — GitHub [jacobach5025-blip/cis270-bacterial-h2a-audit](https://github.com/jacobach5025-blip/cis270-bacterial-h2a-audit) (Release [`v1.0.0`](https://github.com/jacobach5025-blip/cis270-bacterial-h2a-audit/releases/tag/v1.0.0), id 499295372) · Zenodo record [25679399](https://zenodo.org/records/25679399) (v1.0.0 Version DOI [10.5281/zenodo.25679399](https://doi.org/10.5281/zenodo.25679399); Concept DOI [10.5281/zenodo.25679398](https://doi.org/10.5281/zenodo.25679398); resource type Preprint)

## 1. What this package is

A public, computational preprint package that independently audits **Claude Conjecture #270** (*"A deep-sea bacterium may load its contractile injection system with a histone H2A fusion protein"*, Version 1, 2026-12-17T16:21:40Z, <https://conjectures.claude.com/genome-gazing/270>) [1]. It re-verifies the locus, cargo-domain, profile and accession facts from primary records, documents that the conjecture's AlphaFold DB structure evidence is **template-circular** (four H2A/macroH2A templates), and reports **three template-free AlphaFold Server (AF3) jobs × 5 models = 15 models**: the 106-aa H2A core monomer (seed 270001); the H2A core + *Xenopus* H2B P02281 complex (seed 270002); and a **composition-matched shuffled H2A decoy** + the same H2B (seed 270003).

It is **not peer reviewed**, contains **no wet-lab data**, and is **not medical advice**.

## 2. Source data and attribution

| Source | Accession / URL | Use here | Terms |
| --- | --- | --- | --- |
| Claude Conjecture #270 v1 | <https://conjectures.claude.com/genome-gazing/270> | statement of claims (paraphrased, with numbers) | cited as ref [1] |
| UniProt / UniParc / NCBI RefSeq | `A0A1I2WKQ9` (Inactive/DELETED), `UPI0008EF530F`, `WP_090445769.1` (active, 654 aa) | accession status, sequence, H2A-core identity | UniProt / NCBI public data |
| AlphaFold DB | `AF-A0A1I2WKQ9-F1` v6 (`609,223 B`) + confidence JSON | template records (4 H2A templates), pLDDT, TM-align reference | CC BY 4.0 (AlphaFold DB) |
| RCSB PDB | `1KX5` (nucleosome core particle; auth chains C/G H2A, D/H H2B, A/E H3, B/F H4) | histone-chain TM-align reference; H2A–H2B crystal interface (55 C + 58 D residues, 152 pairs) | PDB data |
| UniProt histone controls | P06897 (Xenopus H2A), P04908 (human H2A), P0C0S5 (H2A.Z), P33778 (H2B), P68431 (H3), P62805 (H4), P48781 (HMf-1) | sequence identity and HMM controls | UniProt terms |
| Pfam HMMs | PF00125 (Histone), PF16211 (Histone_H2A_C), PF00808 (CBFD_NFYB_HMF), PF13699 (eCIS_core), CIS-related profiles | domain calls and gathering-cutoff verdicts | Pfam / InterPro terms |
| NCBI GenBank TPA / Datasets / ENA | `CFAFJS010000015.1` (52,488 bp; GCA_983167995.1; PRJEB73266; BioSample SAMEA122371820; ENA ERZ23498432) | contig arithmetic, ORF re-calling, gene30 domain map | NCBI / ENA public data |
| AlphaFold Server output (job 1) | `CIS270_duganella_h2a_core_monomer`, seed 270001, 5 models (106 aa) | MONO metrics, Figures 1–2, 4 | **AlphaFold Server Output Terms of Use** (`terms_of_use.md`) |
| AlphaFold Server output (job 2) | `CIS270_duganella_h2a_core_xenh2b_complex`, seed 270002, 5 models (106 + 126 aa) | COMPLEX metrics and H2A–H2B interface, Figures 1–3 | **AlphaFold Server Output Terms of Use** (`terms_of_use.md`) |
| AlphaFold Server output (job 3) | `CIS270_h2a_shuffled_xenh2b_decoy`, seed 270003, 5 models (shuffled 106 aa + 126 aa; E1 fixed; same composition; 7/106 = 6.6 % identity) | DECOY negative control, Figures 1, 2, 5 | **AlphaFold Server Output Terms of Use** (`terms_of_use.md`) |

Public database records are **not redistributed** in this package except the small derived tables in `results/` and the input FASTA/JSON files in `inputs/`. No AF3 coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are included. The raw AF3 output lives only in the local research folders (`../../../research/cis-h2a-270/af3_h2a_core_monomer/`, `af3_h2a_xenh2b_complex/`, `af3_h2a_shuffled_decoy/`) and the analysis scripts read it from there (`--research-root` to override).

## 3. AI-collaboration notice

The analysis scripts, tables, figures and manuscript were prepared by an AI research assistant (Pickle) working for and under the direction of Gilboda (@gilboda1), Ph.D., who set the scope and is the author of record. All numbers were recomputed from raw public data and raw AF3 output by the scripts in `scripts/`, not copied from the conjecture page.

## 4. Prior-work respect

- Claude Conjecture #270 (Anthropic, Version 1, 2026-12-17) is the origin of the hypothesis (DUF4157 eCIS-core fusion with a C-terminal H2A core in a deep-sea sediment CIS locus). This audit does not claim priority.
- The scoped prior-audit ledger (`results/phase1_verification.json → prior_audit_ledger`) found **0 dedicated prior audits** in the searched public indexes (Zenodo snapshot, GitHub repository/issue search, Europe PMC, OpenAlex, Crossref, PostPrint, general web, hub snapshots; X not searched). This is **not a priority claim**.
- The AFDB template-circularity observation builds on the general fact that AlphaFold DB models record their structural templates in `_ma_template_details`; the specific templates (1ID3 C, 1U35 G, 5Z23 C, 2F8N G) were read from the file itself.

## 5. What this package does NOT claim

1. It does **not** claim that the gene30 H2A fusion is loaded as cargo into a CIS particle, that it binds H2B in the bacterium, that it binds or compacts chromatin, or that the particle fires. No wet-lab experiment was done — **in vitro and in vivo functions are untested**.
2. It does **not** claim the shuffled decoy is a *folded* non-H2A histone-fold control: the decoy is unfolded (chain A all-atom pLDDT 35.1–39.4). A folded H3/H4/bacterial-histone control remains **unrun**.
3. It does **not** claim contact counts or distances alone prove binding: the unfolded decoy still makes 59–121 non-specific contact pairs ≤4.5 Å.
4. It does **not** claim that `useStructureTemplate: false` removes parametric memory: it blocks input templates only (0 template records; no `templates/`); AF3 uses MSAs and the weights may retain histone-fold memory.
5. It does **not** claim that the five models of a job are independent replicates: each job shares **one seed** (270001, 270002, 270003).
6. It does **not** claim to have reproduced the conjecture's large-scale statistics: 94 relatives / 9 H2A cores / 3 phyla; 66,725,340 AFDB chains / 4,528 C-terminal DUF4157 screen; 7-core acidic patch 90 % / H2B face 69 % / H3–H4 contacts; clam-shell 86–89 % copies and read-pair bridging; ESMFold2 H2B pairing — all **[미확인]**.
7. It does **not** claim priority or any first-to-report claim. The prior-audit statement is limited to the searched public indexes; X was not searched.
8. It does **not** claim `A0A1I2WKQ9` is an active UniProt accession: that entry is Inactive/DELETED; RefSeq `WP_090445769.1` is the active identifier.

## 6. Licences

- Code (`scripts/`): MIT (`LICENSE`).
- Manuscript, tables, figures, input JSON (authored works): CC BY 4.0 (`LICENSE-DATA`).
- AF3-derived data: AlphaFold Server Output Terms of Use (`terms_of_use.md`).
- Public database records and prior work remain under their own providers' terms.

**업데이트: 2026-12-27 16:45 KST** · v1.0.0 · published preprint · Version DOI 10.5281/zenodo.25679399 (Concept DOI 10.5281/zenodo.25679398) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561
