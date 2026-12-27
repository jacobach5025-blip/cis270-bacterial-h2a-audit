# scripts/ — execution notes

**업데이트: 2026-12-27 16:15 KST** · Version 1.0.0 (local build pending release / DOI pending)

## Phase 1 re-verification (MANUSCRIPT §3.1–3.2, Figure 4)

| Script | Reads | Writes (`results/`) |
| --- | --- | --- |
| `00_verify_phase1.py` | `research/cis-h2a-270/data/`: `page-270-v1.live.json`, `uniprot_A0A1I2WKQ9.json`, `uniparc_UPI0008EF530F.json`, `afdb_api_A0A1I2WKQ9.json`, `AF-A0A1I2WKQ9-F1-model_v6.cif`, confidence JSON, `1KX5.cif`, `WP_090445769.1.fasta`, UniProt histone controls, Pfam HMMs (+ `cis_hmms/`), `CFAFJS010000015.1.gb`; `research/cis-h2a-270/results/novelty_ledger.json`; the 3 AF3 output folders (`af3_h2a_core_monomer`, `af3_h2a_xenh2b_complex`, `af3_h2a_shuffled_decoy`); `inputs/*.json` | `phase1_verification.json` — page record; prior-audit ledger; accession status (UniProt DELETED, UniParc, RefSeq active 100 % identical); AFDB v6 template records **1ID3 C, 1U35 G, 5Z23 C, 2F8N G**; AFDB pLDDT means (549–654 = 79.21); TM-align AFDB 549–654 vs 1KX5 C 0.811/0.678 (2.12 Å, 95); sequence identity vs 7 histones; HMM scans; contig 52,488 bp / 35 ORFs (+); gene29/30/31 PF13699, gene30 PF00125 594–662, GC3 0.3115, N-term 200 aa identity; template-free checks (**0 `_ma_template` records in 15 model CIFs**, no `templates/`, `msas/` in 3 jobs, job-request checks 3/3); decoy shuffle check (same composition, E1 fixed, 7/106 = 6.6 %). Also copies `phase1_contig_genes.tsv`. |

## AF3 15-model analysis (MANUSCRIPT §3.3–3.5, Figures 1–3, 5)

| Script | Reads | Writes (`results/`) |
| --- | --- | --- |
| `01_analyze_af3_15models.py` | The three AF3 output folders: `summary_confidences_*.json`, `full_data_*.json`, `model_*.cif`, `*_job_request.json`; AFDB v6 mmCIF and `1KX5.cif` under `research/cis-h2a-270/data/`. Default root: `../../../research/cis-h2a-270` (`--research-root`). | `af3_15model_table.csv`, `af3_15model_table.json` (15 rows + per-model contact lists, TM-aligns, Kabsch matrices), `af3_summary.json` (ranges/means, core interface, 1KX5 concordance, decoy block, separation), `verified_numbers.json` (headline numbers + SHA-256 of tables) |
| `02_make_fig1_af3_confidence_pae.py` | `results/af3_15model_table.json`, `af3_summary.json` | `figures/fig1_af3_template_free_15models.png` (300 dpi) + `.pdf` |
| `03_make_fig2_fold_tm_plddt.py` | same | `figures/fig2_fold_comparison_tm_and_plddt.png` + `.pdf` |
| `04_make_fig3_interface.py` | same + raw AF3 `full_data_0.json` (PAE heatmap panel only) under research root | `figures/fig3_h2a_core_h2b_interface.png` + `.pdf` |
| `05_make_fig4_circularity_locus.py` | `results/phase1_verification.json`, `results/af3_15model_table.json`, AFDB confidence JSON | `figures/fig4_template_circularity_and_locus.png` + `.pdf` |
| `06_make_fig5_decoy_contrast.py` | `results/af3_15model_table.json`, `af3_summary.json` | `figures/fig5_shuffled_decoy_negative_control.png` + `.pdf` |
| `07_build_ko_pdf.py` | `figures/*.png`, `results/*.json`, Noto Sans/Serif KR fonts under `reports/assets/fonts/` | `MANUSCRIPT_KO.pdf` (Korean PDF; cover, document info, version history, header/footer with `업데이트` stamp, Figures 1–5, tables, appendices) |

## Metric definitions (docstring of `01_analyze_af3_15models.py`; MANUSCRIPT §2.4)

- ipTM / pTM / ranking_score / has_clash / fraction_disordered / chain_ptm / chain_iptm / chain_pair_iptm / chain_pair_pae_min: verbatim from `summary_confidences_*.json`.
- Cross-chain PAE minimum: summary `chain_pair_pae_min[0][1]` (A→B) / `[1][0]` (B→A); raw full-data matrix (rounded to 0.1 Å) checked separately; minimum residue pairs recorded (`A49–B118` 4/5, `A50–B115` m4; `B42–A59` 5/5).
- pLDDT: mmCIF `B_iso_or_equiv`, reported BOTH as all-atom mean (every heavy atom) and Cα mean; comparisons only within the same convention.
- Contact residue: any heavy atom ≤4.5 Å to the other chain; residue pair: minimum heavy-atom distance ≤4.5 Å; min backbone distance uses N, CA, C, O only.
- Side-chain polar contact: side-chain N/O pair ≤3.5 Å; salt bridge: Asp/Glu O vs Arg/Lys/His N ≤4.0 Å; backbone H-bond: inter-chain backbone N/O ≤3.5 Å.
- 1KX5 C–D crystal interface: chains C (H2A) and D (H2B), auth_asym_id, ≤4.5 Å heavy atom → 55 C + 58 D residues, 152 pairs; concordance after global BLOSUM62 mapping (A vs C 50/105 identities; B vs D 121/122).
- TM-align (tmtools 0.3.0, observed Cα): MONO vs AFDB 549–654 and all eight 1KX5 chains (C/G H2A, D/H H2B, A/E H3, B/F H4); COMPLEX and DECOY: A vs C, B vs D, concatenated AB vs C+D (106+126 vs 128+122); both query- and target-normalised.
- Kabsch Cα RMSD (SVD, no reflection): 5×5 model pairs per job (whole chain, chain A, chain B, 5/5 core interface A residues); monomer vs complex chain A.
- pLDDT shift: complex chain A minus monomer (same convention) per model.
- Decoy sequence: same length (106), same amino-acid composition, position 1 fixed (E), 7/106 = 6.6 % positional identity; chain B identical to the complex job.

## Reproduction

```bash
cd publish/cis270-bacterial-h2a-audit
python3 scripts/00_verify_phase1.py
python3 scripts/01_analyze_af3_15models.py
python3 scripts/02_make_fig1_af3_confidence_pae.py
python3 scripts/03_make_fig2_fold_tm_plddt.py
python3 scripts/04_make_fig3_interface.py
python3 scripts/05_make_fig4_circularity_locus.py
python3 scripts/06_make_fig5_decoy_contrast.py
python3 scripts/07_build_ko_pdf.py
```

Raw AF3 outputs are **not redistributed** (AlphaFold Server Output Terms of Use). Requirements: Python 3.12, `numpy`, `pandas`, `matplotlib`, `biopython`, `reportlab`, `pymupdf`, `pyhmmer`, `pyrodigal`, `tmtools` (see `requirements.txt`).
