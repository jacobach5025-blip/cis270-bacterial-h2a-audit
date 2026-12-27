# #270 AF3 Server inputs — 3 executed jobs (15 models) + 2 prepared, not run

**업데이트: 2026-12-27 16:15 KST** · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561

All job names use alphanumeric characters and underscores only (`CIS270_...`), every
`proteinChain` has **`useStructureTemplate: false`** (dialect `alphafoldserver`, version 3,
one JSON array per job). The submitted `*_job_request.json` files were checked to be
identical to these inputs (name, seed, sequences, `useStructureTemplate`);
see `results/phase1_verification.json → af3_template_free.job_checks`.

| Job (5 models each) | Input file | Seed | Chains | Purpose |
| --- | --- | --- | --- | --- |
| **MONO** | `CIS270_duganella_h2a_core_monomer.json` | **270001** | A = A0A1I2WKQ9 549–654 (**106 aa**) | Re-fold the AFDB v6 region used by the conjecture without any template (the AFDB model used four H2A templates). |
| **COMPLEX** | `CIS270_duganella_h2a_core_xenh2b_complex.json` | **270002** | A = 106 aa H2A core + B = *Xenopus laevis* H2B P02281 (**126 aa**) = 232 aa | Test whether the H2A core forms the canonical H2A–H2B dimer interface. |
| **DECOY** | `CIS270_h2a_shuffled_xenh2b_decoy.json` | **270003** | A = **composition-matched shuffled H2A decoy** (106 aa; E1 fixed; same amino-acid composition; 7/106 = 6.6 % identity to the true core) + B = the same Xenopus H2B P02281 (126 aa) | Negative control: does a scrambled sequence of identical composition still "bind" H2B? |
| *(prepared, not run)* | `CIS270_duganella_full_length_monomer.json` | 270003 (research manifest) | A = A0A1I2WKQ9 1–654 | Full-length Duganella cargo fusion — **not executed** |
| *(prepared, not run)* | `CIS270_sediment_gene30_full_length_monomer.json` | 270004 | A = sediment gene30 1–686 | Full-length sediment cargo fusion — **not executed** |

Other files: `CIS270_sequences_verified.fasta` (all sequences, including the two prepared
but unrun ones), `CIS270_sequence_metadata.json` (lengths, SHA-256, identity checks),
`AF3_INPUT_MANIFEST.json`.

**Honest limits.** The decoy is *unfolded* (chain A all-atom pLDDT 35.1–39.4), so it is a
**composition/charge-random-sticking control**, not a *folded* non-H2A histone-fold control
(H3/H4/bacterial histone) — the latter remains unrun. AF3 confidence is not affinity,
binding or catalysis; `useStructureTemplate: false` blocks input templates only and does
not remove the network's parametric memory; all five models of a job share **one seed**.
AF3 is a hypothesis-generating tool; no wet-lab experiment is included.
