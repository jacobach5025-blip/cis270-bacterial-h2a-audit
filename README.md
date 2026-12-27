# #270 심해 세균 CIS 히스톤 H2A 융합 — 템플릿-프리 AlphaFold 3 15모델 프리프린트 패키지 (A0A1I2WKQ9 549–654 단량체 + Xenopus H2B 복합체 + 조성 동일 셔플 대조군) (v1.0.0 공개 프리프린트; Zenodo Version DOI 10.5281/zenodo.25679399; Concept DOI 10.5281/zenodo.25679398)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25679399-brightgreen.svg)](https://doi.org/10.5281/zenodo.25679399)
[![Concept DOI](https://img.shields.io/badge/Concept%20DOI-10.5281%2Fzenodo.25679398-blue.svg)](https://doi.org/10.5281/zenodo.25679398)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0007--7658--6561-A6CE39.svg)](https://orcid.org/0009-0007-7658-6561)

**업데이트: 2026-12-27 16:45 KST** · **Version 1.0.0** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)** · **v1.0.0 Version DOI: [10.5281/zenodo.25679399](https://doi.org/10.5281/zenodo.25679399)** · **Concept DOI: [10.5281/zenodo.25679398](https://doi.org/10.5281/zenodo.25679398)** (all versions)
**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)
**Status:** public preprint — GitHub [jacobach5025-blip/cis270-bacterial-h2a-audit](https://github.com/jacobach5025-blip/cis270-bacterial-h2a-audit) · Release [`v1.0.0`](https://github.com/jacobach5025-blip/cis270-bacterial-h2a-audit/releases/tag/v1.0.0) (id 499295372) · Zenodo record [25679399](https://zenodo.org/records/25679399) (v1.0.0, Preprint)
**Licence:** code MIT (`LICENSE`) · text, tables, figures CC BY 4.0 (`LICENSE-DATA`) · AF3-derived data under AlphaFold Server Output Terms of Use (`terms_of_use.md`)
**English manuscript:** [`MANUSCRIPT.md`](MANUSCRIPT.md) · **Korean PDF:** [`MANUSCRIPT_KO.pdf`](MANUSCRIPT_KO.pdf)

> **AlphaFold Server Output Terms of Use** apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.

---

## 1. 이 패키지는 무엇인가 (그리고 무엇이 아닌가)

**Claude Conjecture #270** (*A deep-sea bacterium may load its contractile injection system with a histone H2A fusion protein*, Version 1, 2026-12-17T16:21:40Z, status `conjecture`/Open; <https://conjectures.claude.com/genome-gazing/270>)에 대한 **독립 컴퓨테이션 감사·구조 시험**입니다.

1. **Phase 1 재검증** — 원문 v1·Open; 선행 전담 감사 0팀(검색된 공개 인덱스 범위, 우선권 주장 아님); `A0A1I2WKQ9` UniProtKB **Inactive/DELETED**, RefSeq `WP_090445769.1` active·654 aa 100 % 동일; AFDB v6 `549–654` 모델이 **1ID3 C·1U35 G·5Z23 C·2F8N G 4개 H2A/macroH2A 템플릿** 사용(순환 증거); 침전물 contig `CFAFJS010000015.1` 52,488 bp·Pyrodigal 35 ORF(+), gene30 PF13699(73–138)+PF00125(594–662) 융합; GC3 0.3115; cargo N-말단 200 aa 58.8–63.6 %.
2. **Phase 2 AF3 템플릿-프리 15모델** — **3작업 × 5모델 = 15모델** (`useStructureTemplate: false`, 템플릿 레코드 0): **(i) MONO** A0A1I2WKQ9 549–654 (106 aa, seed **270001**), **(ii) COMPLEX** 106 aa + *Xenopus* H2B `P02281` 126 aa (seed **270002**), **(iii) DECOY** 조성 100 % 동일·E1 고정·서열 일치 7/106(6.6 %) 셔플 H2A + 같은 H2B (seed **270003**).
3. **범위가 정해진 선행 감사 장부** — 2026-12-27 공개 인덱스 검색 #270 전담 선행 감사 **0건**(X 미검색 [미확인]; 우선권 주장 아님).

**주장하지 않는 것:** 최초·우선권 주장; AF3가 네트워크 가중치의 구조 기억(parametric memorization)까지 배제했다는 것; CIS cargo 적재·H2B 결합·염색질 기능·입자 발사 (**in vitro·생체 내 미검증**); 조성 동일 셔플 대조군이 **접힌** 비-H2A 히스톤 폴드(H3/H4/세균 히스톤) 대조군이라는 것(그 대조군은 여전히 미실행); 원문 대규모 census(94/9/3, 66,725,340/4,528, 7-core 표면, clam copy) 재현 **[미확인]**.

---

## 2. 핵심 결과 (모두 `scripts/00_verify_phase1.py` + `scripts/01_analyze_af3_15models.py`가 원자료에서 재계산)

### 2.1 Phase 1 — accession·순환성·contig (Figure 4)

- `A0A1I2WKQ9`: UniProtKB **Inactive**, `DELETED` ("Not part of a reference proteome"); UniParc `UPI0008EF530F`; RefSeq **`WP_090445769.1`** active, *Duganella* sp. CF458, **654 aa**, AFDB 서열과 **100 % 동일**. AFDB v6: global pLDDT 51.38; **549–654 평균 79.21** (1–548 평균 45.99).
- **AFDB v6 템플릿 4건 = 1ID3 C (HISTONE H2A.1, P04911) · 1U35 G (H2A family/macroH2A, O75367) · 5Z23 C (Histone H2A type 1-B/E, P04908) · 2F8N G (Core histone macro-H2A.1, O75367)** → 원문 Fig. 2의 TM 0.81은 순환 증거. AFDB 549–654 vs 1KX5 C: TM **0.811/0.678**, RMSD 2.12 Å, 95 aligned (원문 0.81/0.68·95와 일치).
- **서열·프로파일**: 106 aa core vs *Xenopus* H2A `P06897` **52/86 = 60.5 %** (human H2A 61.4 %, H2A.Z 56.7 %, H2B 35.4 %, H3 41.3 %, H4 39.1 %, HMf-1 34.4 %); **PF00125 27.8** (gathering 26.4; 567–636); **PF16211 no hit**; **PF00808 no hit**; PF13699 102.2 (57–130).
- **Contig** `CFAFJS010000015.1` **52,488 bp** (GCA_983167995.1, PRJEB73266; TPA CDS 0개 → Pyrodigal **35 ORF, 전부 +**): gene29 39,631–41,685 (684 aa) · **gene30 41,761–43,821 (686 aa; PF13699 36.3 73–138; PF00125 32.1 594–662)** · gene31 43,879–46,566 (895 aa), 모두 PF13699 36.1/36.3/36.3. GC3 whole **0.3115**, nt 1–593 0.3103, nt 594–686 0.3191. N-term 200 aa identity 63.6/61.5/58.8 %. 구조 유전자: tube PF19266 166.4 (gene15), baseplate V PF04717 66.4 (gene16), gp25 PF04965 61.5 (gene18), TMP PF19268 314.0 (gene21), AAA+ PF00004 137.3 (gene07); sheath PF04984 26.2(sub-gathering); spike/wedge/CIS-ATPase 미검출; tail fibre 0 hit.

### 2.2 템플릿-프리 AF3 MONO (seed 270001, 5모델, 106 aa) — Figure 1·2

- pTM **0.70 (5/5)**, has_clash 0.0 (5/5); **all-atom pLDDT 82.35–83.30**, **Cα 87.21–88.14** (m0 Cα 87.69).
- vs AFDB 549–654: **TM 0.792–0.823** (m0 0.792, RMSD 2.16 Å, 100 aligned).
- vs 1KX5: **H2A C 0.737–0.777 / 0.624–0.653** (m0 0.737/0.624, RMSD 2.56 Å; AFDB 0.811 대비 **−0.074**), H2A G 0.742–0.773, H2B D 0.616–0.648, H2B H 0.615–0.660, H3 A/E 0.591–0.599/0.590–0.598, H4 B/F 0.570–0.611/0.559–0.577 → **H2A가 5/5 최상위, 차순(H2B D) 대비 +0.089 ~ +0.161**.

### 2.3 템플릿-프리 AF3 COMPLEX (seed 270002, 5모델, 106+126 aa) — Figure 1·2·3

- **ipTM 0.78–0.79**, **pTM 0.74–0.75**, chain pTM A 0.72 / B 0.66, has_clash 0.0 (5/5).
- **PAE min A→B 0.81–0.82 Å / B→A 0.85–0.87 Å** (raw matrix 0.8/0.9); cross-chain PAE median 6.2–6.4 Å (A→B <5 Å 45–46 %, <10 Å 57 %, <20 Å 66 %); interface PAE mean 1.82–1.98 Å (median 1.1–1.2).
- **접촉 ≤4.5 Å 155–161쌍**; 계면 잔기 A 52–54 / B 59–62; 5/5 core 51 A + 58 B 잔기(150쌍); min heavy-atom 2.49–2.73 Å; salt bridge 3–5 · side-chain polar 5–8 · backbone H-bond 7.
- **all-atom pLDDT A 83.78–84.42** (단량체 82.35–83.30 대비 **+0.48 ~ +1.63, 5/5 상승**), B 76.18–76.50; Cα A 87.91–88.52 (혼합 +0.83 ~ −0.23).
- TM: A vs 1KX5 C **0.772–0.783**; B vs D **0.701–0.710**; **AB vs 1KX5 C+D 0.759–0.766 / 0.706–0.712** (RMSD **2.14–2.30 Å**, 189–190 aligned). 1KX5 C–D 결정 계면 대비 서열 매핑 후 **H2A 45–46/55, H2B 56–58/58** 회복.

### 2.4 조성 동일 셔플 DECOY 대조군 (seed 270003, 5모델, 106+126 aa) — Figure 1·2·5

- 셔플 H2A: 조성 100 % 동일, E1 고정, 진짜 core 대비 서열 일치 **7/106 = 6.6 %**.
- **ipTM 0.14–0.23**, **pTM 0.31–0.36** (진짜 0.78–0.79 / 0.74–0.75 대비 **+0.55 ~ +0.65 완전 분리**); **PAE min A→B 9.87–12.03 Å / B→A 9.58–11.17 Å**.
- **all-atom pLDDT A 35.10–39.44** (진짜 83.78–84.42) / **B 52.48–56.81** (진짜 76.18–76.50); Cα A 37.60–42.30.
- **vs 1KX5 C+D TM 0.396–0.506 / 0.370–0.473, RMSD 3.40–4.28 Å** (진짜 0.759–0.766 / 0.706–0.712, 2.14–2.30 Å).
- 접촉 쌍 **59–121쌍** (진짜 155–161) — **단, 풀린 사슬도 비특이 접촉 59–121쌍이 생기므로(최소 1.26–2.48 Å) 거리/접촉수만으로 판정하면 안 됨**. 인터페이스 PAE 평균 16.33–19.50 Å.

**정직한 업데이트:** 조성 동일 셔플이 **풀린(unfolded)** 상태이므로 "접힌 비-H2A 히스톤 폴드(H3/H4/세균 히스톤)" 대조군은 **여전히 미실행**입니다. `in vitro`·생체 내 CIS 적재/염색질 기능 미검증, 단일 seed 한계는 유지됩니다.

---

## 3. 패키지 구성

| 경로 | 내용 |
| --- | --- |
| `MANUSCRIPT.md` · `MANUSCRIPT_KO.pdf` | 영문 원고 · 국문 원고 PDF (표지·문서정보·버전 이력·그림 1–5·표·부록, 모든 페이지 `업데이트` 표기) |
| `README.md` · `CITATION.cff` · `NOTICE.md` · `LICENSE` · `LICENSE-DATA` · `terms_of_use.md` | 패키지 메타·인용·출처·AI 협업 고지·라이선스·AF3 약관 |
| `inputs/` | 실행 AF3 입력 JSON 3종(MONO·COMPLEX·DECOY) · `CIS270_sequences_verified.fasta` · `CIS270_sequence_metadata.json` · `AF3_INPUT_MANIFEST.json` · `README_inputs.md` |
| `scripts/00_verify_phase1.py` | Phase 1 재검증 → `results/phase1_verification.json`, `phase1_contig_genes.tsv` |
| `scripts/01_analyze_af3_15models.py` | 15모델 전 지표 → `results/af3_15model_table.csv/.json`, `af3_summary.json`, `verified_numbers.json` |
| `scripts/02_make_fig1_af3_confidence_pae.py` | 그림 1: 15모델 신뢰도·PAE |
| `scripts/03_make_fig2_fold_tm_plddt.py` | 그림 2: fold TM 비교·pLDDT |
| `scripts/04_make_fig3_interface.py` | 그림 3: H2A core–H2B 계면 |
| `scripts/05_make_fig4_circularity_locus.py` | 그림 4: AFDB 템플릿 순환성·locus |
| `scripts/06_make_fig5_decoy_contrast.py` | 그림 5: 셔플 대조군 대비 |
| `scripts/07_build_ko_pdf.py` | 국문 PDF 빌드 |
| `scripts/README.md` · `requirements.txt` | 스크립트 노트 · 의존성 |
| `results/` | 표·요약·검증 수치(SHA-256) · Phase 1 JSON · contig gene table |
| `figures/` | `fig1_af3_template_free_15models`, `fig2_fold_comparison_tm_and_plddt`, `fig3_h2a_core_h2b_interface`, `fig4_template_circularity_and_locus`, `fig5_shuffled_decoy_negative_control` (각 300 dpi `.png` + `.pdf`) |

AF3 원자료(mmCIF·full-data JSON·PAE 행렬·MSA)는 재배포하지 않습니다. 스크립트는 기본으로 `../../../research/cis-h2a-270`를 읽습니다(`--research-root`로 변경).

---

## 4. 재현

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

Requirements: Python 3.12, numpy, pandas, matplotlib, biopython, reportlab, pymupdf, pyhmmer, pyrodigal, tmtools (see `requirements.txt`).

---

## 5. 한 단락 요약

#270은 **진짜 H2A core가 DUF4157 eCIS core의 C-말단에 융합**(gene30, 686 aa; PF13699 73–138 + PF00125 594–662)되어 있다는 서열 주장은 지지됩니다. 그러나 원문의 AFDB v6 구조 증거(TM 0.81)는 **4개 H2A 템플릿을 쓴 순환 증거**이며 `A0A1I2WKQ9`는 현재 UniProtKB에서 DELETED입니다(RefSeq `WP_090445769.1` active). 템플릿을 끈 15모델 AF3 시험에서 106-aa core는 H2A fold로 접히고(TM 0.737–0.777 to 1KX5 C; 히스톤 중 5/5 1위), Xenopus H2B와 함께면 **표준 H2A–H2B 이합체 계면**을 만듭니다(ipTM 0.78–0.79; PAE min 0.81–0.82 Å; AB–CD TM 0.759–0.766; 1KX5 계면 잔기 82–84 %/97–100 % 회복; 페어링 시 pLDDT +0.48~+1.63). 조성 동일 셔플 대조군은 풀려서 인터페이스를 잃습니다(ipTM 0.14–0.23; pLDDT 35–39; PAE min 9.6–12.0 Å). 이는 **가설 생성용 구조 결과**이지 cargo 적재·H2B 결합·염색질 작용의 증거가 아닙니다 — 실험 검증, 접힌 비-H2A 히스톤 대조군, 다중 seed, 원문 대규모 census 재현이 남아 있습니다.

---

**Suggested citation:** Gilboda (@gilboda1), Ph.D. *Template-free AlphaFold 3 audit of a deep-sea bacterial CIS histone H2A fusion (Claude Conjecture #270): AFDB template circularity, a 15-model AF3 test (monomer 106 aa, H2A–H2B complex and a composition-matched shuffled decoy), and a scoped prior-audit ledger.* Version 1.0.0, 2026-12-27 (업데이트: 2026-12-27 16:45 KST). Zenodo v1.0.0 Version DOI [10.5281/zenodo.25679399](https://doi.org/10.5281/zenodo.25679399) (Concept DOI [10.5281/zenodo.25679398](https://doi.org/10.5281/zenodo.25679398); record <https://zenodo.org/records/25679399>); GitHub Release v1.0.0 (<https://github.com/jacobach5025-blip/cis270-bacterial-h2a-audit/releases/tag/v1.0.0>); ORCID 0009-0007-7658-6561.
