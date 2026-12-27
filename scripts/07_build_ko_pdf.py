#!/usr/bin/env python3
# 업데이트: 2026-12-27 16:20 KST
"""07_build_ko_pdf.py — 2026 #270 심해 세균 CIS 히스톤 H2A 융합 템플릿-프리 AF3 15모델 감사논문 PDF 빌더 (ReportLab).

산출물:
  publish/cis270-bacterial-h2a-audit/MANUSCRIPT_KO.pdf
"""
import os

from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak,
                                CondPageBreak, Table, TableStyle, Image, KeepTogether, Flowable,
                                NextPageTemplate)
from reportlab.pdfbase.pdfmetrics import stringWidth

UPDATE_TS = os.environ.get("CIS270_UPDATE_TS") or "2026-12-27 16:15 KST"
VERSION = "v1.0.0"
DATADATE = "2026-12-27"

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PKG))  # workspace root
FONT_DIR = os.path.join(ROOT, "reports", "assets", "fonts")
CHART_DIR = os.path.join(PKG, "figures")
PKG_PDF = os.path.join(PKG, "MANUSCRIPT_KO.pdf")

for name, fn in [
    ("NotoSansKR", "NotoSansKR-Regular.ttf"),
    ("NotoSansKR-Medium", "NotoSansKR-Medium.ttf"),
    ("NotoSansKR-Bold", "NotoSansKR-Bold.ttf"),
    ("NotoSerifKR-Regular", "NotoSerifKR-Regular.ttf"),
    ("NotoSerifKR-SemiBold", "NotoSerifKR-SemiBold.ttf"),
    ("NotoSerifKR-Bold", "NotoSerifKR-Bold.ttf"),
    ("NotoSerifKR-Black", "NotoSerifKR-Black.ttf"),
]:
    pdfmetrics.registerFont(TTFont(name, os.path.join(FONT_DIR, fn)))
addMapping("NotoSansKR", 0, 0, "NotoSansKR")
addMapping("NotoSansKR", 1, 0, "NotoSansKR-Bold")
addMapping("NotoSansKR", 0, 1, "NotoSansKR")
addMapping("NotoSansKR", 1, 1, "NotoSansKR-Bold")
addMapping("NotoSerifKR", 0, 0, "NotoSerifKR-Regular")
addMapping("NotoSerifKR", 1, 0, "NotoSerifKR-Bold")

NAVY = HexColor("#1B2A41")
NAVY_SOFT = HexColor("#2C4360")
SLATE = HexColor("#54657A")
INK = HexColor("#1F2937")
MUTED = HexColor("#6B7A8C")
LIGHT = HexColor("#8A97A8")
RULE = HexColor("#CBD3DD")
RULE_LIGHT = HexColor("#E1E6EC")
PANEL = HexColor("#F4F7FA")
PANEL_WARM = HexColor("#FAF8F3")
GOLD = HexColor("#C8A45C")
GOLD_DARK = HexColor("#8A6A2C")
GREEN = HexColor("#2B6654")
RED_DARK = HexColor("#8E4139")
TERRA = HexColor("#B05A3C")
TERRA_DARK = HexColor("#8D452C")

W, H = A4
LM = 46
RM = 46
CONTENT_W = W - LM - RM


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


S = {}
S["body"] = ParagraphStyle("body", fontName="NotoSansKR", fontSize=8.35, leading=13.05,
                           textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK", spaceAfter=3.4)
S["abstract"] = ParagraphStyle("abstract", fontName="NotoSansKR", fontSize=8.05, leading=12.6,
                               textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK", spaceAfter=3.4)
S["kw"] = ParagraphStyle("kw", fontName="NotoSansKR", fontSize=7.45, leading=11.2,
                         textColor=NAVY_SOFT, alignment=TA_LEFT, wordWrap="CJK")
S["ref"] = ParagraphStyle("ref", fontName="NotoSansKR", fontSize=6.15, leading=8.5,
                          textColor=INK, alignment=TA_LEFT, wordWrap="CJK", leftIndent=15,
                          firstLineIndent=-15, spaceAfter=1.3)
S["small"] = ParagraphStyle("small", fontName="NotoSansKR", fontSize=7.1, leading=10.6,
                            textColor=SLATE, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=3)
S["caption"] = ParagraphStyle("caption", fontName="NotoSansKR", fontSize=7.2, leading=10.0,
                              textColor=INK, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=4)
S["note"] = ParagraphStyle("note", fontName="NotoSansKR", fontSize=6.35, leading=8.9,
                           textColor=MUTED, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=6, spaceBefore=2.5)
S["figcap"] = ParagraphStyle("figcap", fontName="NotoSansKR", fontSize=7.1, leading=10.0,
                             textColor=INK, wordWrap="CJK", alignment=TA_LEFT, spaceBefore=2.5, spaceAfter=5)
S["h1"] = ParagraphStyle("H1", fontName="NotoSerifKR-Bold", fontSize=16.0, leading=21.0,
                         textColor=NAVY, wordWrap="CJK", spaceBefore=0, spaceAfter=2, alignment=TA_LEFT)
S["h2"] = ParagraphStyle("H2", fontName="NotoSerifKR-Bold", fontSize=11.3, leading=15.6,
                         textColor=NAVY, wordWrap="CJK", spaceBefore=5.5, spaceAfter=2.0, alignment=TA_LEFT,
                         keepWithNext=1)
S["h3"] = ParagraphStyle("h3", fontName="NotoSansKR-Bold", fontSize=9.2, leading=12.6,
                         textColor=NAVY_SOFT, wordWrap="CJK", spaceBefore=3.8, spaceAfter=1.6, alignment=TA_LEFT,
                         keepWithNext=1)
S["cell"] = ParagraphStyle("cell", fontName="NotoSansKR", fontSize=6.9, leading=9.55,
                           textColor=INK, wordWrap="CJK", alignment=TA_LEFT)
S["cellh"] = ParagraphStyle("cellh", fontName="NotoSansKR-Bold", fontSize=6.9, leading=9.55,
                            textColor=white, wordWrap="CJK", alignment=TA_LEFT)
S["cellf"] = ParagraphStyle("cellf", fontName="NotoSansKR-Bold", fontSize=6.9, leading=9.55,
                            textColor=NAVY, wordWrap="CJK", alignment=TA_LEFT)
S["kpi_l"] = ParagraphStyle("kpi_l", fontName="NotoSansKR", fontSize=6.5, leading=9.0,
                            textColor=MUTED, alignment=TA_LEFT)
S["kpi_v"] = ParagraphStyle("kpi_v", fontName="NotoSansKR-Bold", fontSize=9.6, leading=12.6,
                            textColor=NAVY, alignment=TA_LEFT)
S["callout_t"] = ParagraphStyle("callout_t", fontName="NotoSansKR-Bold", fontSize=7.9, leading=10.8,
                                textColor=NAVY, alignment=TA_LEFT, spaceAfter=1.5)
S["callout_b"] = ParagraphStyle("callout_b", fontName="NotoSansKR", fontSize=7.35, leading=11.1,
                                textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK")


class Rule(Flowable):
    def __init__(self, width, thickness=1.0, color=GOLD, space_before=4, space_after=6, align="left"):
        Flowable.__init__(self)
        self.width = width
        self.thickness = thickness
        self.color = color
        self.sb = space_before
        self.sa = space_after
        self.align = align
        self.height = thickness + space_before + space_after

    def draw(self):
        c = self.canv
        c.saveState()
        c.setFillColor(self.color)
        y = self.sa
        if self.align == "left":
            x = 0
        elif self.align == "center":
            x = (CONTENT_W - self.width) / 2.0
        else:
            x = CONTENT_W - self.width
        c.rect(x, y, self.width, self.thickness, fill=1, stroke=0)
        c.restoreState()


def P(text, style="body"):
    return Paragraph(text, S[style])


def h1(num, title, need=300):
    return [CondPageBreak(need),
            Paragraph(f'<font name="NotoSansKR-Bold" size="8" color="#C8A45C">{num}</font>',
                      ParagraphStyle("h1num", fontName="NotoSansKR-Bold", fontSize=8.5, leading=11,
                                     textColor=GOLD, spaceAfter=1)),
            Paragraph(title, S["h1"]),
            Rule(64, 2.2, NAVY, 2, 10, "left")]


def h2(text):
    return [CondPageBreak(230), Paragraph(f'<font color="#C8A45C">▍</font> {text}', S["h2"])]


def h3(text):
    return Paragraph(text, S["h3"])


def make_table(data, widths, header=True, first_bold=True, font_size=6.9, leading=9.6,
               aligns=None, zebra=True, header_bg=NAVY, top_pad=1.8, bottom_pad=1.8, pad_lr=3.2):
    rows = []
    for i, row in enumerate(data):
        rr = []
        for j, val in enumerate(row):
            if isinstance(val, Paragraph):
                rr.append(val)
                continue
            if header and i == 0:
                st = S["cellh"]
            elif j == 0 and first_bold:
                st = S["cellf"]
            else:
                st = S["cell"]
            st = ParagraphStyle(st.name + "_x", parent=st, fontSize=font_size, leading=leading)
            rr.append(Paragraph(str(val), st))
        rows.append(rr)
    t = Table(rows, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    cmds = [
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), pad_lr),
        ("RIGHTPADDING", (0, 0), (-1, -1), pad_lr),
        ("TOPPADDING", (0, 0), (-1, -1), top_pad),
        ("BOTTOMPADDING", (0, 0), (-1, -1), bottom_pad),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, HexColor("#DCE2E9")),
        ("LINEABOVE", (0, 0), (-1, 0), 0.9, NAVY),
        ("LINEBELOW", (0, -1), (-1, -1), 0.9, NAVY),
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("TEXTCOLOR", (0, 0), (-1, 0), white),
    ]
    if zebra and len(rows) > 2:
        for r in range(1, len(rows)):
            if r % 2 == 0:
                cmds.append(("BACKGROUND", (0, r), (-1, r), HexColor("#F5F7FA")))
    if header:
        cmds.append(("LINEBELOW", (0, 0), (-1, 0), 0.9, NAVY))
    t.setStyle(TableStyle(cmds))
    return t


def table_block(num, title, table, note=None):
    items = [Spacer(1, 2),
             Paragraph(f'<font color="#1B2A41"><b>표 {num}.</b></font>  {title}', S["caption"]),
             table]
    items.append(Paragraph(note, S["note"]) if note else Spacer(1, 8))
    return KeepTogether(items)


def table_split(num, title, table, note=None):
    items = [Spacer(1, 2),
             Paragraph(f'<font color="#1B2A41"><b>표 {num}.</b></font>  {title}', S["caption"]),
             table]
    items.append(Paragraph(note, S["note"]) if note else Spacer(1, 6))
    return items


def figure_block(num, fname, caption, width=None):
    width = width or CONTENT_W
    path = os.path.join(CHART_DIR, fname)
    img = Image(path)
    ratio = img.imageHeight / img.imageWidth
    img.drawWidth = width
    img.drawHeight = width * ratio
    img.hAlign = "CENTER"
    return KeepTogether([
        Spacer(1, 4), img,
        Paragraph(f'<font color="#1B2A41"><b>그림 {num}.</b></font>  {caption}', S["figcap"]),
    ])


def callout(title, text, accent=GOLD, bg=HexColor("#F4F7FA")):
    inner = [[Paragraph(esc(title), S["callout_t"])], [Paragraph(text, S["callout_b"])]]
    t = Table(inner, colWidths=[CONTENT_W - 14], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("LINEBEFORE", (0, 0), (0, -1), 3.0, accent),
        ("LEFTPADDING", (0, 0), (-1, -1), 11),
        ("RIGHTPADDING", (0, 0), (-1, -1), 11),
        ("TOPPADDING", (0, 0), (-1, 0), 7),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 1),
        ("TOPPADDING", (0, 1), (-1, 1), 1),
        ("BOTTOMPADDING", (0, 1), (-1, 1), 8),
    ]))
    return KeepTogether([Spacer(1, 2), t, Spacer(1, 7)])


def kpi_strip(items):
    cells = []
    for label, value in items:
        cells.append([Paragraph(esc(label), S["kpi_l"]), Paragraph(value, S["kpi_v"])])
    inner = [[c[0] for c in cells], [c[1] for c in cells]]
    n = len(items)
    t = Table(inner, colWidths=[CONTENT_W / n] * n, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), PANEL),
        ("LINEABOVE", (0, 0), (-1, 0), 1.4, NAVY),
        ("LINEBELOW", (0, -1), (-1, -1), 0.4, RULE),
        ("LINEAFTER", (0, 0), (-2, -1), 0.4, RULE_LIGHT),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, 0), 6),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 0),
        ("TOPPADDING", (0, 1), (-1, 1), 1),
        ("BOTTOMPADDING", (0, 1), (-1, 1), 7),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    return KeepTogether([t, Spacer(1, 8)])


TITLE_KO = "Claude Conjecture #270 (심해 세균 CIS 히스톤 H2A 융합) 독립 컴퓨테이션 감사"
SUBTITLE_KO = "템플릿-프리 AF3 15모델 (MONO 106 aa · H2A–H2B 복합체 · 조성 동일 셔플 대조군) · AFDB 1ID3/1U35/5Z23/2F8N 순환성 감사 · 선행 감사 0팀(검색된 공개 인덱스 범위)"


def _wrap(text, font, size, maxw):
    out, cur = [], ""
    for ch in text:
        if stringWidth(cur + ch, font, size) > maxw and cur:
            out.append(cur)
            cur = ch
        else:
            cur += ch
    if cur:
        out.append(cur)
    return out


def draw_cover(c, doc):
    c.saveState()
    c.setFillColor(HexColor("#FBFAF7"))
    c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(NAVY)
    c.rect(0, H - 10, W, 12, fill=1, stroke=0)
    c.rect(0, 0, 7, H, fill=1, stroke=0)

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 9)
    c.drawString(LM + 4, H - 70, "RESEARCH PAPER · PREPRINT", charSpace=2.2)
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR", 7.8)
    c.drawRightString(W - LM, H - 70, f"데이터 기준일 {DATADATE} (KST)  |  버전 {VERSION}")
    c.setStrokeColor(RULE)
    c.setLineWidth(0.7)
    c.line(LM + 4, H - 84, W - LM, H - 84)

    c.setFillColor(NAVY)
    c.roundRect(LM + 4, H - 126, 520, 22, 2, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("NotoSansKR-Bold", 6.7)
    c.drawCentredString(LM + 4 + 260, H - 119.5,
                        "CLAUDE CONJECTURE #270  ·  eCIS + H2A FUSION  ·  A0A1I2WKQ9 549–654  ·  TEMPLATE-FREE AF3 3 JOBS / 15 MODELS")

    c.setFillColor(NAVY)
    c.setFont("NotoSerifKR-Black", 19.4)
    c.drawString(LM + 2, H - 190, "Claude Conjecture #270 (심해 세균 CIS 히스톤 H2A)")
    c.setFont("NotoSerifKR-Black", 19.2)
    c.drawString(LM + 2, H - 228, "템플릿-프리 AF3 15모델 독립 감사")
    c.drawString(LM + 2, H - 262, "— H2A core 단량체 · H2B 복합체 · 조성 동일 셔플 대조군")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR-Medium", 6.15)
    c.drawString(LM + 4, H - 286,
                 "3작업 15모델(seed 270001–270003): MONO 106 aa · COMPLEX (+Xenopus H2B 126 aa) · DECOY (조성 동일 셔플 H2A + H2B) · useStructureTemplate: false · templates/ 0 · MSAs 사용")
    c.setFillColor(TERRA_DARK)
    c.setFont("NotoSansKR-Medium", 6.15)
    c.drawString(LM + 4, H - 303,
                 "— “AFDB v6는 1ID3 C·1U35 G·5Z23 C·2F8N G 4개 H2A 템플릿 모델 — 순환. 템플릿을 끈 AF3는 H2A fold(TM 0.737–0.777)와 ipTM 0.78–0.79 이합체를 재현, 조성 동일 셔플은 0.14–0.23으로 붕괴.”")
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR", 5.85)
    c.drawString(LM + 4, H - 320,
                 "AF3 3잡(15모델) · PDB 1KX5 (auth chain C/G·D/H·A/E·B/F) · PF00125/PF16211/PF00808/PF13699 · AlphaFold DB A0A1I2WKQ9 v6 · GenBank CFAFJS010000015.1")
    c.setFillColor(GOLD)
    c.rect(LM + 4, H - 338, 54, 2.4, fill=1, stroke=0)

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 8.0)
    c.drawString(LM + 4, H - 360, "핵심 수치 — 템플릿-프리 AF3 15모델 (3작업 × 5모델)", charSpace=0.6)

    px, py, pw, ph = LM + 4, H - 508, W - 2 * LM - 8, 118
    c.setFillColor(white)
    c.setStrokeColor(RULE_LIGHT)
    c.setLineWidth(0.7)
    c.roundRect(px, py, pw, ph, 3, fill=1, stroke=1)
    stats = [
        ("AFDB v6 템플릿 4건", "1ID3·1U35\n5Z23·2F8N", "4개 모두 H2A/macroH2A → 순환 증거\nAF3 15모델 템플릿 레코드 0", RED_DARK),
        ("MONO — H2A core", "TM 0.737–0.777", "pTM 0.70 (5/5) · all-atom pLDDT 82.35–83.30\n1KX5 H2A 최상위 5/5 · AFDB 0.811 대비 −0.074", GREEN),
        ("COMPLEX + H2B", "ipTM 0.78–0.79", "PAE min 0.81–0.82 Å · 접촉 155–161쌍\nAB–CD TM 0.759–0.766 · 1KX5 계면 45–46/55·56–58/58", GOLD_DARK),
        ("DECOY 셔플 H2A", "ipTM 0.14–0.23", "pLDDT A 35.1–39.4 (풀림) · PAE 9.87–12.03 Å\n+0.55~+0.65 완전 분리 · 비특이 접촉 59–121쌍", TERRA),
    ]
    colw = pw / 4.0
    for i, (nm, val, sub, col) in enumerate(stats):
        cx = px + colw * i
        if i > 0:
            c.setStrokeColor(RULE_LIGHT)
            c.line(cx, py + 12, cx, py + ph - 12)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 6.4)
        c.drawString(cx + 6, py + ph - 20, nm)
        c.setFillColor(NAVY)
        vlines = val.split("\n")
        c.setFont("NotoSerifKR-Bold", 13.2 if len(vlines) == 1 and len(val) < 13 else 10.5)
        for k, line in enumerate(vlines):
            c.drawString(cx + 5, py + ph - 46 - k * 15, line)
        c.setFillColor(MUTED)
        c.setFont("NotoSansKR", 4.9)
        for k, line in enumerate(sub.split("\n")):
            c.drawString(cx + 6, py + ph - 78 - k * 8.6, line)
        c.setFillColor(col)
        c.rect(cx + 6, py + 14, 28, 1.8, fill=1, stroke=0)

    c.setFillColor(TERRA)
    c.setFont("NotoSansKR-Bold", 6.1)
    c.drawString(LM + 6, H - 521, "＋ 정직한 한계: 조성 동일 셔플은 풀린(unfolded) 상태 — 접힌 비-H2A 히스톤 폴드(H3/H4/세균 히스톤) 대조군은 여전히 미실행 · in vitro/생체 내 기능 미검증 · 단일 seed")

    c.setFillColor(GOLD)
    c.rect(LM + 4, H - 578, 2.2, 42, fill=1, stroke=0)
    c.setFillColor(HexColor("#33465C"))
    c.setFont("NotoSerifKR-Regular", 7.4)
    c.drawString(LM + 18, H - 550,
                 "“AFDB A0A1I2WKQ9 v6의 템플릿은 1ID3 C·1U35 G·5Z23 C·2F8N G였다 — H2A 유사도는 순환 증거다.”")
    c.drawString(LM + 18, H - 565, "“템플릿을 끈 AF3는 H2A fold와 표준 H2A–H2B 계면을 재현했고, 조성 동일 셔플은 풀려 사라졌다 — 단, 가중치의 기억과 실험 미검증은 남는다.”  — Ⅲ장")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR", 6.5)
    c.drawString(LM + 18, H - 580, "본 논문 Ⅲ장 결과 요지")

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 8.0)
    c.drawString(LM + 4, H - 604, "가설 판정 한눈에", charSpace=0.6)
    vx, vy, vw, vh = LM + 4, H - 668, W - 2 * LM - 8, 54
    c.setFillColor(PANEL)
    c.setStrokeColor(RULE_LIGHT)
    c.roundRect(vx, vy, vw, vh, 2, fill=1, stroke=1)
    verdicts = [
        ("H2A core fold (템플릿-프리)", "구조 지지 (컴퓨테이션)", "TM 0.737–0.777 · H2A 최상위 5/5", GREEN),
        ("H2A–H2B 계면", "구조 지지 (컴퓨테이션)", "ipTM 0.78–0.79 · PAE 0.81–0.82 Å", GOLD_DARK),
        ("조성 동일 셔플 대조", "완전 분리 (5/5)", "ipTM 0.14–0.23 · pLDDT A 35–39", TERRA),
        ("cargo 적재·in vitro 기능", "미검증", "습식 실험 없음 · 생체 내 미검증", RED_DARK),
    ]
    vw4 = vw / 4.0
    for i, (h, deg, verdict, col) in enumerate(verdicts):
        cx = vx + vw4 * i
        if i > 0:
            c.setStrokeColor(RULE_LIGHT)
            c.line(cx, vy + 8, cx, vy + vh - 8)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 6.9)
        c.drawString(cx + 8, vy + vh - 14, h)
        c.setFillColor(NAVY)
        c.setFont("NotoSansKR-Medium", 6.3)
        c.drawString(cx + 8, vy + vh - 27, deg)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 6.0)
        c.drawString(cx + 8, vy + 9, verdict)

    c.setStrokeColor(RULE)
    c.setLineWidth(0.7)
    c.line(LM + 4, 172, W - LM, 172)
    meta = [
        ("데이터 기준일", "2026-12-27 (KST)", LM + 4),
        ("작성일", "2026-12-27", LM + 114),
        ("업데이트", UPDATE_TS, LM + 186),
        ("버전", VERSION, LM + 366),
        ("작성", "길보다 (@gilboda1), Ph.D.", LM + 418),
    ]
    for lab, val, x in meta:
        c.setFillColor(MUTED)
        c.setFont("NotoSansKR-Bold", 6.4)
        c.drawString(x, 152, lab)
        c.setFillColor(GOLD_DARK if lab == "업데이트" else NAVY)
        c.setFont("NotoSansKR-Bold" if lab == "업데이트" else "NotoSansKR-Medium", 7.0 if lab != "작성" else 6.3)
        c.drawString(x, 135, val)
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR-Bold", 6.6)
    c.drawString(LM + 4, 106, "문서 성격 · 자원 유형")
    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Medium", 6.75)
    c.drawString(LM + 4, 89, "로컬 프리프린트 패키지 (local build pending release / DOI pending · 원격 push 없음) — 컴퓨테이션 · 동료심사 전 · 습식 실험 없음 · 의료 조언 아님")
    c.setFillColor(GOLD_DARK)
    c.setFont("NotoSansKR-Bold", 6.1)
    c.drawString(LM + 4, 72,
                 f"업데이트: {UPDATE_TS}  ·  버전 {VERSION}  ·  ORCID 0009-0007-7658-6561  ·  선행 감사 0팀(검색된 공개 인덱스 범위) · 로컬 패키지")
    c.setStrokeColor(RULE_LIGHT)
    c.line(LM + 4, 56, W - LM, 56)
    c.setFillColor(LIGHT)
    c.setFont("NotoSansKR", 5.9)
    c.drawString(LM + 4, 40,
                 "모든 수치는 scripts/01_analyze_af3_15models.py · scripts/00_verify_phase1.py로 재현 · AF3 출력은 Output Terms 적용 (좌표 재배포 없음)")
    c.drawRightString(W - LM, 40, "2026 © 길보다")
    c.restoreState()


def _header_footer(c, doc):
    if doc.page == 1:
        return
    c.saveState()
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR", 6.7)
    c.drawString(LM, H - 46, "Claude Conjecture #270 (심해 세균 CIS 히스톤 H2A) 독립 감사 — 템플릿-프리 AF3 15모델 (MONO · COMPLEX · DECOY)")
    c.drawRightString(W - RM, H - 46, f"PREPRINT · 업데이트 {UPDATE_TS}")
    c.setStrokeColor(RULE_LIGHT)
    c.setLineWidth(0.6)
    c.line(LM, H - 54, W - RM, H - 54)
    c.line(LM, 46, W - RM, 46)
    c.setFillColor(LIGHT)
    c.setFont("NotoSansKR", 6.0)
    c.drawString(LM, 33,
                 f"업데이트: {UPDATE_TS}  ·  {VERSION}  ·  ORCID 0009-0007-7658-6561  ·  로컬 패키지 (local build pending release / DOI pending)  ·  AF3 Terms 적용  ·  의료 조언 아님")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR-Bold", 7.7)
    c.drawRightString(W - RM, 32.5, f"{doc.page:02d}")
    c.restoreState()


class PaperDoc(BaseDocTemplate):
    def __init__(self, filename, **kw):
        BaseDocTemplate.__init__(self, filename, pagesize=A4,
                                 leftMargin=LM, rightMargin=RM, topMargin=68, bottomMargin=62,
                                 title=TITLE_KO,
                                 author="길보다 (@gilboda1), Ph.D.",
                                 subject="Claude Conjecture #270 심해 세균 CIS 히스토 H2A 융합 독립 컴퓨테이션 감사 — 템플릿-프리 AF3 15모델 (MONO 106 aa, H2A–H2B complex, shuffled decoy) · AFDB 순환성 감사",
                                 keywords="Claude Conjecture 270; eCIS; DUF4157; PF13699; histone H2A; PF00125; A0A1I2WKQ9; WP_090445769.1; CFAFJS010000015.1; 1KX5; AlphaFold Server; template-free; useStructureTemplate; decoy; ipTM; PAE; pLDDT; TM-align",
                                 creator="길보다 (@gilboda1), Ph.D.")
        frame_cover = Frame(LM, 56, CONTENT_W, H - 112, id="cover", leftPadding=0, rightPadding=0,
                            topPadding=0, bottomPadding=0)
        frame_body = Frame(LM, 56, CONTENT_W, H - 56 - 56, id="body", leftPadding=0, rightPadding=0,
                           topPadding=0, bottomPadding=0)
        self.addPageTemplates([
            PageTemplate(id="cover", frames=[frame_cover], onPage=draw_cover),
            PageTemplate(id="body", frames=[frame_body], onPage=_header_footer),
        ])


# ------------------------------------------------------------------ content
def build_story():
    st = []
    st.append(NextPageTemplate("body"))
    st.append(Spacer(1, 1))
    st.append(PageBreak())

    # ------------------------------------------------ Abstract
    st.append(Paragraph("초록 (Abstract)", S["h2"]))
    st.append(P(
        "<b>배경.</b> Claude Conjecture #270(Version 1, 2026-12-17T16:21:40Z, status conjecture/Open; "
        "conjectures.claude.com/genome-gazing/270)은 심해 퇴적물 세균이 <b>수축성 주사계(CIS; eCIS 유사)</b>를 가지며, "
        "그 cargo가 <b>DUF4157/PF13699 eCIS-core + C-말단 히스톤 H2A core 융합</b>이라고 제안한다. 52.5-kb contig 끝 세 cargo 유전자 중 "
        "가운데 <code>gene30</code>(686 aa)이 C-말단에 H2A core를 가지며, AFDB 모델 <code>AF-A0A1I2WKQ9-F1</code> v6의 "
        "549–654 영역이 H2A와 구조적으로 유사(TM 0.81)하다고 보고한다. 그러나 그 AFDB 모델은 <b>H2A 템플릿으로 만든 모델</b>이어서 증거가 순환일 수 있다.", "abstract"))
    st.append(P(
        "<b>방법.</b> 두 단계, 모두 로컬 컴퓨테이션이다. <i>Phase 1(원자료 재검증):</i> 원문 v1·Open 확인, 범위 한정 선행 감사 장부, "
        "UniProt/UniParc/RefSeq 상태, AFDB v6 mmCIF의 <code>_ma_template_details</code> 파싱, AFDB pLDDT, TM-align(tmtools; PDB 1KX5 "
        "auth chain C/G=H2A, D/H=H2B, A/E=H3, B/F=H4), BLOSUM62-local 서열 동일성(히스톤 7종), Pfam HMM(PF00125·PF16211·PF00808·PF13699), "
        "contig <code>CFAFJS010000015.1</code>(52,488 bp) Pyrodigal ORF 재호출·전 단백질 HMM 스캔·GC3·N-말단 동일성. "
        "<i>Phase 2(AlphaFold Server, AF3; 템플릿-프리):</i> <b>3작업 × 5모델 = 15모델</b>, 모두 <code>useStructureTemplate: false</code>: "
        "(i) <b>MONO</b> — A0A1I2WKQ9 549–654(106 aa; seed <b>270001</b>), (ii) <b>COMPLEX</b> — 106 aa + <i>Xenopus laevis</i> H2B "
        "<code>P02281</code>(126 aa) = 232 aa(seed <b>270002</b>), (iii) <b>DECOY</b> — <b>조성 동일 셔플 H2A</b>(106 aa; E1 고정; 조성 100 % 동일; "
        "서열 일치 7/106 = 6.6 %) + 같은 H2B(seed <b>270003</b>). 모든 지표를 AF3 원자료에서 Python으로 재계산했다(scripts/01_analyze_af3_15models.py).", "abstract"))
    st.append(P(
        "<b>결과.</b> <i>(1) Accession.</i> <code>A0A1I2WKQ9</code>는 <b>UniProtKB Inactive/DELETED</b>(\"Not part of a reference proteome\"; "
        "UniParc UPI0008EF530F)이고, RefSeq <b>WP_090445769.1</b>은 active이며 AFDB 654-aa 서열과 <b>100 % 동일</b>하다(Duganella sp. CF458). "
        "<i>(2) 템플릿 순환성.</i> AFDB v6 549–654(AFDB pLDDT 평균 79.21; 전장 51.38)는 <b>1ID3 C(HISTONE H2A.1, P04911)·1U35 G(H2A family/macroH2A, O75367)·"
        "5Z23 C(Histone H2A type 1-B/E, P04908)·2F8N G(Core histone macro-H2A.1, O75367)</b> 4개 H2A/macroH2A 템플릿을 사용했다. 1KX5 C 대비 TM "
        "<b>0.811/0.678</b>(RMSD 2.12 Å, 95 aligned)은 원문 0.81/0.68과 일치 — 그러나 템플릿 때문이다. <i>(3) 서열·프로파일.</i> 106-aa core는 "
        "Xenopus H2A P06897과 <b>52/86 = 60.5 %</b> 일치(Hs H2A 61.4 %, H2A.Z 56.7 %, H2B 35.4 %, H3 41.3 %, H4 39.1 %, HMf-1 34.4 %); PF00125 "
        "<b>27.8</b>(gathering 26.4; 567–636); <b>PF16211·PF00808 hit 없음</b>; PF13699 102.2(57–130). <i>(4) Contig.</i> 52,488 bp; TPA CDS 0개 → "
        "Pyrodigal <b>35 ORF 전부 +</b>; gene29(39,631–41,685, 684 aa)·<b>gene30(41,761–43,821, 686 aa)</b>·gene31(43,879–46,566, 895 aa) 모두 "
        "PF13699(36.1/36.3/36.3), gene30 <b>PF00125 594–662</b>(32.1); N-말단 200 aa 58.8–63.6 %; GC3 0.3115. 구조 유전자: tube PF19266 166.4, "
        "baseplate V PF04717 66.4, gp25 PF04965 61.5, TMP PF19268 314.0, AAA+ PF00004 137.3; sheath PF04984 26.2(sub-gathering); spike·wedge·"
        "CIS-ATPase·tail fibre 미검출. <i>(5) MONO(5모델, seed 270001).</i> pTM <b>0.70 (5/5)</b>, has_clash 0.0 (5/5); all-atom pLDDT "
        "<b>82.35–83.30</b>, Cα <b>87.21–88.14</b>(m0 87.69). TM vs AFDB 549–654 <b>0.792–0.823</b>(m0 0.792, RMSD 2.16 Å); vs <b>1KX5 C(H2A) "
        "0.737–0.777 / 0.624–0.653</b>(m0 0.737/0.624, RMSD 2.56 Å — AFDB 0.811 대비 <b>−0.074</b>); vs H2B D 0.616–0.648, H4 B 0.570–0.611, "
        "H3 A 0.591–0.599 → <b>H2A가 5/5 최상위(+0.089 ~ +0.161)</b>. <i>(6) COMPLEX(5모델, seed 270002).</i> <b>ipTM 0.78–0.79</b>, <b>pTM 0.74–0.75</b>, "
        "chain pTM A 0.72 / B 0.66, has_clash 0.0; <b>PAE min A→B 0.81–0.82 Å / B→A 0.85–0.87 Å</b>(raw matrix 0.8/0.9); interface PAE 평균 1.82–1.98 Å; "
        "<b>접촉 155–161쌍 ≤4.5 Å</b>(계면 잔기 A 52–54, B 59–62; 5/5 core 51 A + 58 B, 150쌍); H2A core all-atom pLDDT <b>83.78–84.42</b>(단량체 "
        "82.35–83.30 대비 <b>+0.48 ~ +1.63, 5/5</b>); TM <b>AB vs 1KX5 C+D 0.759–0.766 / 0.706–0.712</b>(RMSD <b>2.14–2.30 Å</b>, 189–190 aligned); "
        "서열 매핑 후 1KX5 계면 잔기 <b>H2A 45–46/55, H2B 56–58/58</b> 회복. <i>(7) DECOY(5모델, seed 270003).</i> <b>ipTM 0.14–0.23</b>, <b>pTM 0.31–0.36</b>, "
        "PAE min <b>A→B 9.87–12.03 Å / B→A 9.58–11.17 Å</b>, all-atom pLDDT <b>A 35.10–39.44 / B 52.48–56.81</b>(풀림), TM vs 1KX5 C+D "
        "<b>0.396–0.506 / 0.370–0.473</b>(RMSD 3.40–4.28 Å); ipTM 격차 <b>+0.55 ~ +0.65</b>로 완전 분리. 단, 풀린 사슬도 비특이 접촉 "
        "<b>59–121쌍</b>(최소 1.26–2.48 Å)을 만들므로 <b>거리/접촉수만으로 판정하면 안 된다</b>. <i>(8) 선행 감사.</i> 검색 공개 인덱스에서 0팀(우선권 주장 아님).", "abstract"))
    st.append(P(
        "<b>결론.</b> 서열 주장은 지지된다: gene30은 진짜 H2A core와 eCIS core의 융합이다. 그러나 원문의 AFDB 구조 증거는 <b>순환</b>이며 "
        "accession은 현재 DELETED다. 템플릿을 끈 AF3에서 106-aa core는 H2A fold로 접히고(TM 0.737–0.777; 히스톤 중 5/5 1위), Xenopus H2B와 "
        "함께면 <b>표준 H2A–H2B 이합체 계면</b>을 만든다(ipTM 0.78–0.79; PAE 0.81–0.82 Å; AB–CD TM 0.759–0.766; 1KX5 계면 82–84 %/97–100 % 회복; "
        "페어링 시 pLDDT 상승). 조성 동일 셔플 대조군은 풀려 인터페이스를 잃는다. 이는 <b>가설 생성용 구조 결과</b>이지 cargo 적재·H2B 결합·"
        "염색질 작용·CIS 기능의 증거가 아니다: 습식 실험 없음, 셔플은 풀린 상태(접힌 비-H2A 히스톤 폴드 대조군 미실행), 단일 seed, 가중치 기억 "
        "가능성, 원문 대규모 census <b>[미확인]</b>.", "abstract"))
    st.append(Spacer(1, 3))
    st.append(P(
        "<b>키워드:</b> Claude Conjecture #270 · eCIS · DUF4157 · PF13699 · 히스톤 H2A · PF00125 · A0A1I2WKQ9 · WP_090445769.1 · "
        "CFAFJS010000015.1 · gene30 · AlphaFold DB 템플릿 순환성 · AlphaFold Server · AF3 · template-free · useStructureTemplate · "
        "단량체 · H2A–H2B 이합체 · 1KX5 · 셔플 대조군 · ipTM · PAE · pLDDT · TM-align", "kw"))

    st.append(Spacer(1, 5))
    st.append(kpi_strip([
        ("AFDB v6 템플릿", "4건 (1ID3·1U35·5Z23·2F8N)"),
        ("MONO pTM / TM(C)", "0.70 · 0.737–0.777"),
        ("COMPLEX ipTM", "0.78–0.79"),
        ("DECOY ipTM", "0.14–0.23"),
    ]))

    # Document information
    st.append(Spacer(1, 2))
    st.append(Paragraph("문서 정보", S["h2"]))
    doc_rows = [
        ["항목", "값"],
        ["제목", "Template-free AlphaFold 3 audit of a deep-sea bacterial CIS histone H2A fusion (Claude Conjecture #270): AFDB template circularity, a 15-model AF3 test (monomer 106 aa, H2A–H2B complex and a composition-matched shuffled decoy), and a scoped prior-audit ledger (국문: Claude Conjecture #270 심해 세균 CIS 히스톤 H2A 융합 템플릿-프리 AF3 15모델 독립 감사)"],
        ["저자", "길보다 (Gilboda, @gilboda1), Ph.D. · ORCID 0009-0007-7658-6561"],
        ["버전 · 자원 유형", "v1.0.0 · 프리프린트(Preprint) — 컴퓨테이션 · 동료심사 전 · 습식 실험 데이터 없음"],
        ["상태", "로컬 프리프린트 패키지 (local build pending release / DOI pending · 원격 GitHub push·Release·Zenodo·이메일 없음)"],
        ["업데이트", "업데이트: 2026-12-27 16:15 KST"],
        ["데이터 기준일", "2026-12-27 (KST): AF3 작업 3종 <b>15모델</b>(MONO 5 + COMPLEX 5 + DECOY 5), UniProt/UniParc/RefSeq, AlphaFold DB v6, PDB 1KX5, GenBank CFAFJS010000015.1, Pfam HMM"],
        ["AF3 입력", "입력 JSON 3종 <b>모두 실행(15모델)</b> — MONO(seed 270001), COMPLEX(seed 270002), DECOY(seed 270003); 준비된 전장 입력 2종은 미실행"],
        ["라이선스", "코드 MIT (LICENSE) · 원고·표·그림 CC BY 4.0 (LICENSE-DATA) · AF3 유래 데이터는 AlphaFold Server Output Terms of Use (terms_of_use.md)"],
        ["성격", "컴퓨테이션 프리프린트 · 습식 실험 없음 · 의료 조언 아님"],
    ]
    st.append(make_table(doc_rows, [78, CONTENT_W - 78], font_size=6.8, leading=9.5))

    st.append(Spacer(1, 5))
    st.append(Paragraph("버전 이력", S["h3"]))
    ver_rows = [
        ["버전", "날짜 · 업데이트", "변경 내용"],
        ["v1.0.0", "2026-12-27 · 업데이트: 2026-12-27 16:15 KST",
         "첫 로컬 빌드: Phase 1 재검증(scripts/00_verify_phase1.py → results/phase1_verification.json); 템플릿-프리 AF3 3작업 15모델 재계산"
         "(scripts/01_analyze_af3_15models.py → results/af3_15model_table.csv/.json, af3_summary.json, verified_numbers.json); 그림 1–5 (300 dpi PNG + PDF); "
         "MANUSCRIPT.md, MANUSCRIPT_KO.pdf, README.md, CITATION.cff, NOTICE.md, LICENSE, LICENSE-DATA, terms_of_use.md; 로컬 git 단일 커밋."],
    ]
    st.append(make_table(ver_rows, [40, 118, CONTENT_W - 158], font_size=6.6, leading=9.2))

    st.append(Spacer(1, 6))
    st.append(callout(
        "정직한 범위 고지 (업데이트: 2026-12-27 16:15 KST)",
        "2026-12-27 검색한 공개 인덱스(Zenodo 스냅샷, GitHub 저장소·이슈 검색, Europe PMC, OpenAlex, Crossref, PostPrint, 캐시된 일반 웹, 허브 스냅샷)에서 "
        "<b>#270 전담 선행 감사 0팀</b> — 검색된 인덱스에 한정한 진술이며 <b>우선권 주장이 아니다</b>(X 미검색 [미확인]). 원문 대규모 수치(94/9/3, "
        "66,725,340/4,528, 7-core 표면, clam copy)는 <b>재현하지 않았다 [미확인]</b>. <b>in vitro·생체 내 CIS 적재·H2B 결합·염색질 기능은 미검증</b>이다. "
        "템플릿-프리 AF3는 <b>입력 템플릿</b>만 차단하며 가중치의 파라메트릭 기억은 제거하지 못한다(MSA 사용). 세 작업의 다섯 모델은 각각 <b>단일 seed</b>로 "
        "독립 반복이 아니다. 조성 동일 셔플 대조군은 <b>풀린(unfolded)</b> 상태이므로 <b>접힌 비-H2A 히스톤 폴드(H3/H4/세균 히스톤) 대조군은 여전히 미실행</b>이다.",
        accent=TERRA, bg=HexColor("#FBF6F0")))

    st.append(Spacer(1, 4))
    st.append(callout(
        "AlphaFold Server Output Terms of Use",
        "이 원고의 AF3 유래 신뢰도 지표·PAE 통계·pLDDT·거리·접촉·계면 통계·TM 비교는 AlphaFold Server 출력에서 계산된 파생물이며 "
        "<b>AlphaFold Server Output Terms of Use</b>(alphafoldserver.com/output-terms; terms_of_use.md)의 적용을 받는다. 이 패키지에는 AF3 출력 좌표(mmCIF), "
        "full-data JSON, PAE 행렬, MSA를 재배포하지 않는다.",
        accent=GOLD, bg=HexColor("#F4F7FA")))

    # ------------------------------------------------ 1. Introduction
    st += h1("Ⅰ", "1. 서론")
    st += h2("1.1 난제 #270 원문")
    st.append(P(
        "Claude Conjecture #270(Anthropic; Version 1, 2026-12-17T16:21:40Z; status <code>conjecture</code>/Open; 페이지 SHA-256 "
        "<code>d1895108…7449</code>; conjectures.claude.com/genome-gazing/270)의 제목은 “A deep-sea bacterium may load its contractile "
        "injection system with a histone H2A fusion protein”이다. 원문의 주장은 다음과 같다."))
    c_rows = [
        ["#", "주장 (원문)", "원문이 댄 수치·접근번호"],
        ["C1", "심해 퇴적물 52.5-kb contig의 flavobacterium-like 세균이 CIS 유전자 클러스터(sheath·tube·spike·baseplate·tape measure·ATPase)를 가진다.",
         "52.5 kb; 35 genes; ERZ23498432 / SAMN12826204 / PRJEB73266"],
        ["C2", "클러스터 끝 세 유전자가 모두 DUF4157(PF13699) cargo domain.", "3 genes at the end"],
        ["C3", "세 단백질은 N-말단을 57–65 % identity로 공유.", "57–65 %"],
        ["C4", "가운데 단백질은 공유 N-말단 + 미특성 ~360-aa domain + C-말단 H2A core; Xenopus H2A와 48/85 잔기 일치.", "48/85; ~360 aa"],
        ["C5", "GC3가 세 유전자에서 균일(오염 DNA 아님).", "0.31–0.32"],
        ["C6", "read pair가 ATPase→core 모든 junction을 bridge; 조개 껍데기 시료에 86–89 % nt identity 근접 copy.", "86–89 % nt"],
        ["C7", "94개 친척 중 9개가 H2A core로 끝남; 3문(Bacteroidota·Acidobacteriota·Pseudomonadota); GC3 0.32–0.95.", "94 / 9 / 3 phyla"],
        ["C8", "AFDB 66,725,340 chain 중 DUF4157 C-말단 4,528개 화면에서 histone은 Duganella A0A1I2WKQ9 하나뿐; 549–654가 H2A와 유사.",
         "66,725,340; 4,528; pLDDT 79; TM 0.81/0.68; 95 aligned"],
        ["C9", "비교 대상은 PDB 1KX5 chain C(H2A); A0A1I2WKQ9는 654-aa Duganella 단백질.", "AFDB A0A1I2WKQ9; 1KX5 C"],
        ["C10", "7개 완전 core는 acidic patch 90 %, H2B face 69 %, H3/H4 contact 20개 중 1–7개만 보존(대조 93 %/60 %/≥10).", "90 % / 69 % / 1–7 of 20"],
        ["C11", "H2B pairing은 ESMFold2로 모델링; pairing은 untested.", "ESMFold2; untested"],
        ["C12", "데이터: ERZ23498432/SAMN12826204/PRJEB73266, Logan SRR/ERR, IMG taxa, Duganella WP_090445769.1/GCF_900113115.1, 1KX5, AF-A0A1I2WKQ9.", "8 data blocks"],
    ]
    st.extend(table_split("1", "Claude Conjecture #270 (v1)의 주장과 증거 (원문 확인).",
                          make_table(c_rows, [20, 240, CONTENT_W - 260], font_size=6.4, leading=8.9)))
    st.append(P(
        "원문이 스스로 밝힌 한계: <i>“Gene position and shared sequence alone do not show that the H2A fusion protein is cargo.”</i> · "
        "<i>“The system's firing is uncertain because the contig lacks a recognizable gene for the target-binding tail fiber.”</i> · "
        "<i>“pairing with H2B is untested.”</i> · <i>“The screen would miss cargo lacking DUF4157 or a modeled C-terminal region.”</i>", "small"))
    st.append(Spacer(1, 3))

    st += h2("1.2 감사 범위와 선행 감사 장부")
    st.append(P(
        "이 패키지는 공개 데이터와 AlphaFold Server로 <b>컴퓨테이션으로만</b> 답할 수 있는 질문을 다룬다: (i) 서열·도메인·좌표·profile 사실이 원자료에서 재현되는가? "
        "(ii) AFDB 구조 증거가 H2A 템플릿 때문에 <b>순환</b>인가? (iii) 템플릿을 끄고 AF3로 접으면 106-aa H2A core가 H2A fold로 접히는가? "
        "(iv) Xenopus H2B와 함께면 표준 H2A–H2B 계면을 만드는가, 그리고 <b>조성 동일 셔플 H2A</b>는 이 계면을 만들지 못하는가? "
        "이 감사는 원문의 대규모 census(94/9/3, 66.7M/4,528, 7-core, clam copy)를 재실행하지 않으며 <b>습식 실험을 하지 않는다</b>."))
    st.append(Spacer(1, 2))
    pa_rows = [
        ["출처", "검색", "#270 관련 발견", "판정"],
        ["<b>Zenodo</b>", "“Claude Conjectures” 36건 스냅샷(11:40 KST; 14:40 KST 이후 live API 403) + #270 키워드", "전담 감사 0; 270건 전체 메타·workbench 레코드만", "0팀"],
        ["<b>GitHub 저장소·이슈</b>", "claude conjecture 270; genome-gazing 270; A0A1I2WKQ9; CFAFJS010000015; histone H2A contractile injection system; bacterial histone H2A fusion; eCIS histone; H2A eCIS", "accession·주제 쿼리 0; ‘270’ 포함 저장소는 270건 전체 번역·메타·workbench", "0팀"],
        ["<b>Europe PMC</b>", "“Claude Conjecture”=1(Liu H. 리뷰 프리프린트); accession·contig·ERZ=0; “histone H2A” AND “contractile injection system”=0", "#270 전담 감사 없음", "0팀"],
        ["<b>OpenAlex / Crossref</b>", "#270·accession 쿼리", "270건 전체 메타 감사·Liu 리뷰·OSF scoring protocol·Pinho 리더보드만", "0팀"],
        ["<b>PostPrint / 일반 웹 / 허브</b>", "site:postprint.net #270 쿼리; 일반 웹; EvoMeter(124)·Pinho(100) grep", "기존 PVC/eCIS 생물학·grant 목록·270건 가이드만", "0팀"],
        ["X (Twitter)", "미검색", "—", "[미확인]"],
    ]
    st.extend(table_split("2", "선행 감사 장부 (2026-12-27; 검색된 공개 인덱스 범위).",
                          make_table(pa_rows, [104, 172, CONTENT_W - 276 - 30, 30], font_size=6.3, leading=8.8)))
    st.append(P(
        "<b>범위 한정 진술: 검색된 공개 인덱스에서 #270 전담 선행 감사 0팀(우선권 주장 아님).</b> 270건 전체를 다룬 메타·번역·workbench 감사는 여럿 있으나 "
        "#270만을 데이터로 정면 검증한 팀은 없다.", "small"))

    # ------------------------------------------------ 2. Methods
    st += h1("Ⅱ", "2. 자료와 방법")
    st += h2("2.1 증거 기반")
    st.append(P(
        "모든 입력은 공개 기록 또는 공개 기록에서 로컬 계산한 것이다(2026-12-27 KST 조회): 원문 page JSON/HTML; UniProt <code>A0A1I2WKQ9</code>(Inactive), "
        "UniParc <code>UPI0008EF530F</code>, RefSeq <code>WP_090445769.1</code> FASTA; AlphaFold DB v6 <code>AF-A0A1I2WKQ9-F1-model_v6.cif</code>(609,223 B) 및 "
        "confidence JSON; PDB <code>1KX5.cif</code>(nucleosome core particle; auth chain C/G H2A, D/H H2B, A/E H3, B/F H4); UniProt 히스톤 대조 P06897·P04908·"
        "P0C0S5·P33778·P68431·P62805·P48781; Pfam HMM PF00125·PF16211·PF00808·PF13699 및 CIS 관련 profile; NCBI GenBank TPA <code>CFAFJS010000015.1</code>"
        "(52,488 bp; GCA_983167995.1, PRJEB73266; TPA BioSample SAMEA122371820); ENA analysis <code>ERZ23498432</code>. "
        "<b>AF3 출력</b>(재배포 안 함): <code>af3_h2a_core_monomer/</code>, <code>af3_h2a_xenh2b_complex/</code>, <code>af3_h2a_shuffled_decoy/</code>. "
        "templates/ 폴더는 세 작업 모두 생성되지 않았고 msas/는 존재한다."))

    st += h2("2.2 AlphaFold Server 작업 설계 (템플릿-프리, 3작업 × 5모델 = 15모델)")
    j_rows = [
        ["작업 (5모델)", "입력 파일 (inputs/)", "조성", "Seed", "useStructure<br/>Template", "출력 템플릿<br/>레코드", "실행"],
        ["<b>MONO</b>", "CIS270_duganella_h2a_core_monomer.json", "A = A0A1I2WKQ9 549–654 (<b>106 aa</b>)", "<b>270001</b>", "<b>false</b>", "<b>0</b>", "예"],
        ["<b>COMPLEX</b>", "CIS270_duganella_h2a_core_xenh2b_complex.json", "A = 106 aa + B = <i>Xenopus</i> H2B P02281 (<b>126 aa</b>) = 232 aa", "<b>270002</b>", "<b>false</b>", "<b>0</b>", "예"],
        ["<b>DECOY</b>", "CIS270_h2a_shuffled_xenh2b_decoy.json", "A = 조성 동일 셔플 H2A(<b>106 aa</b>; E1 고정; 7/106=6.6 % identity) + B = 같은 H2B(126 aa)", "<b>270003</b>", "<b>false</b>", "<b>0</b>", "예"],
        ["(준비, 미실행)", "CIS270_duganella_full_length_monomer.json · CIS270_sediment_gene30_full_length_monomer.json", "A = A0A1I2WKQ9 1–654 (654 aa) · sediment gene30 1–686 (686 aa)", "—", "false", "—", "아니오"],
    ]
    st.append(table_block("3", "AF3 작업 설계 — 입력 JSON은 제출된 *_job_request.json과 동일(3/3: 이름·seed·서열·useStructureTemplate 검증).",
                          make_table(j_rows, [50, 130, 126, 32, 58, 46, 28], font_size=5.9, leading=8.4)))
    st.append(P(
        "<b>설계 이유.</b> AFDB 템플릿 문제(§3.2)를 먼저 확인한 뒤 모든 proteinChain에 <code>\"useStructureTemplate\": false</code>를 설정했다"
        "(dialect: alphafoldserver, version: 3). <b>MONO</b>는 원문 Fig. 2가 쓴 106-aa 영역을 템플릿 없이 다시 접는 최소 시험이다. "
        "<b>COMPLEX</b>는 H2B와의 표준 이합체 계면 형성 여부를, <b>DECOY</b>는 조성이 같고 서열만 뒤섞은 대조가 같은 계면을 만드는지(조성/전하 "
        "비특이 결합 배제)를 시험한다. 다만 이것은 <b>입력 템플릿만</b> 차단한다 — AF3는 MSA를 만들고 사용하며(msas/ 세 작업 모두 존재), "
        "가중치에는 히스톤 fold의 파라메트릭 기억이 남아 있을 수 있다."))

    st += h2("2.3 AlphaFold DB 템플릿 순환성 감사")
    st.append(P(
        "AFDB 모델 <code>AF-A0A1I2WKQ9-F1-model_v6.cif</code>의 <code>_ma_template_details</code>·<code>_ma_template_ref_db_details</code> 루프를 직접 파싱해 "
        "템플릿 목록을 얻었다(§3.2 표 6). 15개 AF3 model CIF에서 <code>_ma_template*</code> 레코드 수(각 0줄)와 templates/ 디렉터리 존재(없음)를 확인했다. "
        "TM-align(tmtools 0.3.0, 관측 Cα)은 AFDB 549–654 대 1KX5 8개 사슬과 각 AF3 모델에 대해 계산했다."))

    st.append(CondPageBreak(440))
    st += h2("2.4 지표 정의 (AF3 원자료에서 재계산) — scripts/01_analyze_af3_15models.py docstring과 동일")
    m_rows = [
        ["양", "정의"],
        ["ipTM, pTM, ranking_score, has_clash, fraction_disordered, chain_ptm, chain_iptm, chain_pair_iptm, chain_pair_pae_min", "summary_confidences_*.json에서 그대로"],
        ["교차 사슬 PAE 최솟값", "chain_pair_pae_min[0][1](A→B) / [1][0](B→A); raw full-data PAE 행렬(JSON에서 0.1 Å 반올림)의 방향별 블록 최솟값도 별도 확인; 최솟값 잔기쌍 기록(A49–B118 4/5·A50–B115 m4; B42–A59 5/5)"],
        ["cross-chain PAE 분포", "방향별 106×126 블록의 중앙값과 <5/<10/<20 Å 비율"],
        ["interface PAE", "그 모델에서 heavy-atom 접촉(≤4.5 Å)인 잔기쌍의 PAE(양방향) 평균·중앙값·최솟값·최댓값"],
        ["pLDDT", "mmCIF B_iso_or_equiv — <b>all-atom 평균</b>(모든 heavy atom)과 <b>Cα 평균</b>을 모두 보고; 비교는 같은 기준끼리만(all-atom vs all-atom, Cα vs Cα)"],
        ["접촉 잔기 / 잔기쌍", "상대 사슬까지 heavy atom ≤4.5 Å / 최소 heavy-atom 거리 ≤4.5 Å인 (resA, resB)"],
        ["최소 heavy-atom / 최소 backbone 거리", "사슬 간 최소 heavy-atom 거리 / N·CA·C·O만 사용한 최소 거리"],
        ["side-chain polar / salt bridge / backbone H-bond", "곁사슬 N/O 쌍 ≤3.5 Å / 반대 전하 곁사슬(Asp·Glu O vs Arg·Lys·His N) ≤4.0 Å / 사슬 간 backbone N/O ≤3.5 Å"],
        ["1KX5 C–D 결정 계면", "auth chain C(H2A)·D(H2B); 상대 사슬까지 heavy atom ≤4.5 Å → 55 C + 58 D 잔기, 152쌍; 전역 BLOSUM62 매핑(모델→1KX5) 후 일치율"],
        ["TM-align", "tmtools, 관측 Cα: MONO vs AFDB 549–654 및 1KX5 8사슬; COMPLEX·DECOY는 A vs C, B vs D, 연결한 AB vs C+D(106+126 vs 128+122); query·target 정규화 모두 보고"],
        ["Kabsch Cα RMSD", "SVD fit(반사 없음): 작업별 5×5 모델 쌍(전체·chain A·chain B·5/5 core interface A), monomer vs complex chain A"],
        ["pLDDT 이동", "complex chain A − monomer (동일 기준) 모델별"],
    ]
    st.append(table_block("4", "지표 정의.", make_table(m_rows, [148, CONTENT_W - 148], font_size=6.3, leading=8.8)))

    st += h2("2.5 통계 처리와 재현")
    st.append(P(
        "작업당 n = 5모델이며 다섯 모델은 <b>하나의 seed</b>에서 나온 것으로 <b>독립 반복이 아니다</b>. 범위(min–max)와 평균은 기술 통계일 뿐이며 p값은 보고하지 않는다. "
        "재현: scripts/00_verify_phase1.py → results/phase1_verification.json; scripts/01_analyze_af3_15models.py → results/af3_15model_table.csv/.json, "
        "af3_summary.json, verified_numbers.json; scripts/02–06 → 그림 1–5; scripts/07_build_ko_pdf.py → 이 PDF. 생성 표의 SHA-256은 results/verified_numbers.json에 기록했고, "
        "AF3 원자료는 research/cis-h2a-270/에만 둔다."))

    # ------------------------------------------------ 3. Results
    st += h1("Ⅲ", "3. 결과")
    st += h2("3.1 Phase 1 재검증 — accession, contig, cargo domain, 서열 profile")
    st.append(P(
        "<b>Accession.</b> UniProtKB <code>A0A1I2WKQ9</code>는 <b>Inactive</b>, <code>inactiveReason: DELETED</code>(“Not part of a reference proteome”); "
        "UniParc <code>UPI0008EF530F</code>; RefSeq <b><code>WP_090445769.1</code></b>(Duganella sp. CF458, taxid 1884368)은 active, 654 aa로 AFDB 서열과 "
        "<b>100 % 동일</b>(SHA-256 <code>ffb5c870…5a1b0</code>). 106-aa core 549–654: "
        "<code>EANLADPAPPPPAAVATRSARAGLVFPVGRLHRRLGAHTGVRVQPGAAVYLGGVMEYLTAELLELAGNEVAFDQRQRIDPSHLRKALYGDEELRDLLEDVLNKQDQ</code> "
        "(SHA-256 <code>ad8ce010…65c08f</code>)."))
    st.append(P(
        "<b>Contig.</b> <code>CFAFJS010000015.1</code> = <b>52,488 bp</b>(GCA_983167995.1; PRJEB73266); TPA GenBank 레코드에 <b>CDS feature 0개</b> → "
        "Pyrodigal 3.7.1 meta로 <b>35 ORF, 전부 + strand</b>. 표 5는 HMM 스캔 결과다."))
    g_rows = [
        ["gene", "좌표 (+)", "aa", "주요 HMM hit (score; gathering)", "해석"],
        ["gene07", "8,810–12,424", "1,204", "PF00004 AAA 137.3(689–819, 969–1096); PF07728 34.4; PF13401 35.8; PF13604 30.7", "AAA+ ATPase 후보(eCIS PF30665 미검출)"],
        ["gene11", "15,309–16,892", "527", "PF04984 Phage_sheath_1 26.2 (<b>gathering 31.4 미만</b>)", "약한 sheath 후보(sub-gathering)"],
        ["gene15", "18,038–18,718", "226", "PF19266 CIS_tube <b>166.4</b>(5–158)", "tube — 명확"],
        ["gene16", "18,715–20,511", "598", "PF04717 Phage_base_V <b>66.4</b>(375–449)", "baseplate V — 명확"],
        ["gene18", "20,819–21,244", "141", "PF04965 GPW_gp25 <b>61.5</b>(32–121)", "baseplate wedge gp25-like — 명확"],
        ["gene21", "27,782–31,924", "1,380", "PF19268 CIS_TMP <b>314.0</b>(6–300; 993–1378)", "tape measure — 명확"],
        ["<b>gene29</b>", "39,631–41,685", "684", "<b>PF13699 eCIS_core 36.1</b>(67–132)", "cargo 1"],
        ["<b>gene30</b>", "41,761–43,821", "<b>686</b>", "<b>PF13699 36.3</b>(73–138); <b>PF00125 Histone 32.1</b>(<b>594–662</b>)", "<b>H2A-fusion cargo 2</b>"],
        ["<b>gene31</b>", "43,879–46,566", "895", "<b>PF13699 36.3</b>(77–142)", "cargo 3"],
    ]
    st.append(table_block("5", "침전물 contig CFAFJS010000015.1 — CIS 구조 유전자·cargo 도메인 (results/phase1_verification.json).",
                          make_table(g_rows, [30, 58, 26, 168, 104], font_size=6.0, leading=8.5)))
    st.append(P(
        "• PF13699은 과거 <b>DUF4157</b>로 불리던 <b>eCIS core domain</b> 프로파일이다. • <b>spike(PF19267)·eCIS wedge(PF40149)·CIS ATPase(PF30665) profile은 검출되지 않았고</b> "
        "tail-fibre profile(PF03335·PF03406·PF05268·PF06820)도 hit가 없다 — 원문이 밝힌 ‘인식 가능한 tail fibre 없음’과 일치한다. "
        "• 세 cargo <b>N-말단 200 aa pairwise identity: gene29–30 63.6 %, gene29–31 61.5 %, gene30–31 58.8 %</b>(원문 57–65 %와 일치). "
        "• <b>gene30 GC3: whole 0.3115; nt 1–593 0.3103; nt 594–686 0.3191.</b> "
        "• Sec-type signal peptide 소수성 core 없음(Kyte–Doolittle 휴리스틱: N-말단 50 aa 내 7-aa 최대 1.43/0.89/1.09)."))
    st.append(P(
        "<b>서열 profile.</b> 106-aa core의 BLOSUM62-local identity: Xenopus H2A P06897 <b>52/86 = 60.5 %</b>(원문 48/85=56.5 %는 정렬 parameter 차이); "
        "human H2A P04908 <b>51/83 = 61.4 %</b>; H2A.Z P0C0S5 51/90=56.7 %; H2B P33778 35.4 %; H3 P68431 41.3 %; H4 P62805 39.1 %; archaeal HMf-1 34.4 %. "
        "Pfam HMM: <b>PF00125 Histone 27.8</b>(gathering 26.4; 567–636; 진짜 H2A/H2B/H3 대조는 60–135 bits) — 문턱에 가깝게 통과; "
        "<b>PF16211 Histone_H2A_C hit 없음</b>(Xenopus 73.1; 92–125) — C-말단 docking domain 결손; <b>PF00808 CBFD_NFYB_HMF hit 없음</b>(HMf-1 77.5) — "
        "고세균 HMF 아니어; <b>PF13699 eCIS_core 102.2</b>(57–130, 146–162, 298–316). UniParc 도메인 주석은 PANTHER PTHR23430(Histone H2A)·PROSITE PS00046·"
        "CDD cd00074·PRINTS PR00620·SMART SM00414를 포함한다. <b>판정: 진짜 H2A 계열 histone-fold core(HMF-like 아님). 단 PF00125 하나만으로 H2A를 특정했다고 말하면 안 된다.</b>"))

    st += h2("3.2 AlphaFold DB A0A1I2WKQ9 v6는 템플릿 기반의 순환 구조 모델")
    t6 = [
        ["모델 세트", "_ma_template_details<br/>레코드", "템플릿 (PDB·chain·설명)", "useStructure<br/>Template", "templates/<br/>폴더"],
        ["AFDB A0A1I2WKQ9 v6 (global pLDDT 51.38; 549–654 79.21)", "<b>4</b>", "<b>1ID3 C</b> HISTONE H2A.1 (P04911) · <b>1U35 G</b> H2A family/macroH2A (O75367) · <b>5Z23 C</b> Histone H2A type 1-B/E (P04908) · <b>2F8N G</b> Core histone macro-H2A.1 (O75367)", "(AFDB 파이프라인)", "—"],
        ["AF3 MONO (5모델)", "<b>0</b>", "없음", "<b>false</b>", "0"],
        ["AF3 COMPLEX (5모델)", "<b>0</b>", "없음", "<b>false</b>", "0"],
        ["AF3 DECOY (5모델)", "<b>0</b>", "없음", "<b>false</b>", "0"],
    ]
    st.append(table_block("6", "AlphaFold DB A0A1I2WKQ9 v6의 템플릿 레코드 vs 템플릿-프리 AF3 작업(15모델).",
                          make_table(t6, [92, 52, 206, 58, 52], font_size=6.2, leading=8.7)))
    t7 = [
        ["1KX5 사슬 (auth)", "H2A C", "H2A G", "H2B D", "H2B H", "H3 A", "H3 E", "H4 B", "H4 F"],
        ["AFDB 549–654 TM (query/target)", "<b>0.811/0.678</b>", "0.824/0.688", "0.619/0.554", "0.612/0.548", "0.572/0.464", "0.573/0.465", "0.581/0.598", "0.546/0.563"],
        ["RMSD (Å) / aligned", "2.12 / 95", "2.05 / 96", "2.88 / 89", "3.42 / 93", "2.12 / 73", "2.14 / 73", "3.54 / 88", "2.98 / 77"],
    ]
    st.append(table_block("7", "AFDB v6 549–654 vs PDB 1KX5 8개 히스톤 사슬 (TM-align; 원문 0.81/0.68·95 재현 — 그러나 4개 H2A 템플릿 기반).",
                          make_table(t7, [80, 56, 52, 52, 52, 52, 52, 52, 52], font_size=6.1, leading=8.4, pad_lr=2.0)))
    st.append(P(
        "AFDB 549–654의 pLDDT는 N-말단이 낮고(1–548 평균 45.99; 200–500 39.95) H2A core에서만 높다(549–654 79.21; 557–654 82.63). "
        "<b>4개 템플릿이 모두 H2A/macroH2A 사슬이므로 원문 Fig. 2의 TM 0.81은 독립 구조 증거가 아니다.</b>"))

    st += h2("3.3 템플릿-프리 AF3 MONO — H2A fold가 템플릿 없이 나타난다")
    st.append(P(
        "단량체 5모델(seed 270001, 106 aa)은 <b>pTM 0.70 (5/5)</b>, has_clash 0.0(5/5), fraction_disordered 0.19–0.28, ranking score 0.80–0.84, "
        "chain-pair PAE min 0.76이다. all-atom pLDDT <b>82.35–83.30</b>, Cα pLDDT <b>87.21–88.14</b>(m0 87.69). AFDB 549–654(같은 106 aa) 대비 TM "
        "<b>0.792–0.823</b>(m0 0.792, RMSD 2.16 Å, 100 aligned). 1KX5 히스톤 사슬 대비 TM(query 정규화, 5모델 범위): "
        "<b>C(H2A) 0.737–0.777</b> (target 0.624–0.653; RMSD 1.74–2.56 Å; 92–95 aligned), G(H2A) 0.742–0.773, D(H2B) 0.616–0.648, H(H2B) 0.615–0.660, "
        "A/E(H3) 0.591–0.599/0.590–0.598, B/F(H4) 0.570–0.611/0.559–0.577. <b>H2A(C)가 5/5 최상위, 차순(H2B D) 대비 +0.089 ~ +0.161.</b> "
        "템플릿-프리 TM(m0 0.737)은 템플릿 기반 AFDB(0.811)보다 <b>−0.074</b>(범위 −0.074 ~ −0.034) 낮지만 fold는 유지된다(그림 1·2)."))
    t8 = [
        ["지표 (MONO, n = 5)", "범위 (min–max)", "비고"],
        ["pTM / chain pTM", "0.70–0.70 / 0.70", "5/5 동일"],
        ["has_clash / fraction_disordered", "0.0 (5/5) / 0.19–0.28", "ranking 0.80–0.84"],
        ["all-atom pLDDT (106 aa)", "<b>82.35–83.30</b>", "m0 82.79"],
        ["Cα pLDDT (106 aa)", "<b>87.21–88.14</b>", "m0 87.69"],
        ["TM vs AFDB 549–654", "<b>0.792–0.823</b>", "m0 0.792, RMSD 2.16 Å, 100 aligned"],
        ["TM vs 1KX5 C (H2A), query / target", "<b>0.737–0.777 / 0.624–0.653</b>", "m0 0.737/0.624, RMSD 2.56 Å, 94 aligned (−0.074 vs AFDB 0.811)"],
        ["TM vs 1KX5 D (H2B) / B (H4) / A (H3)", "0.616–0.648 / 0.570–0.611 / 0.591–0.599", "H2A 우위 +0.089 ~ +0.161"],
        ["Kabsch Cα RMSD, 5×5 모델 쌍 (106 Cα)", "0.571–1.989 Å", "단일 seed 5모델 변이"],
    ]
    st.append(table_block("8", "AF3 MONO (seed 270001, 106 aa) — 핵심 지표.", make_table(t8, [132, 150, 124], font_size=6.4, leading=8.9)))
    st.append(figure_block("1", "fig1_af3_template_free_15models.png",
                           "템플릿-프리 AF3 15모델 — MONO(270001)·COMPLEX(270002)·DECOY(270003). (A) pTM/ipTM, (B) all-atom pLDDT, (C) Cα pLDDT, "
                           "(D) chain-pair PAE minimum, (E) 인터페이스 접촉 수, (F) cross-chain PAE 비율. 점 = 모델 1개, 가로 막대 = 평균. "
                           "다섯 모델은 하나의 seed로 독립 생물학적 반복이 아니다. AF3 출력 파생 — Output Terms 적용."))

    st += h2("3.4 템플릿-프리 AF3 COMPLEX — 확신도 높은 표준 H2A–H2B 이합체 계면")
    st.append(P(
        "복합체 5모델(seed 270002, 232 aa)은 <b>ipTM 0.78–0.79</b>, <b>pTM 0.74–0.75</b>, chain pTM A 0.72 / B 0.66, A–B pair iPTM 0.78–0.79, "
        "ranking 0.92–0.94, has_clash 0.0(5/5)이다. <b>PAE 최솟값 A→B 0.81–0.82 Å, B→A 0.85–0.87 Å</b>(raw matrix 0.8/0.9); cross-chain PAE 중앙값 "
        "6.2–6.4 Å(A→B <5 Å 45–46 %, <10 Å 57 %, <20 Å 66 %); 접촉 쌍 interface PAE 평균 <b>1.82–1.98 Å</b>(중앙값 1.1–1.2). "
        "all-atom pLDDT <b>A 83.78–84.42 / B 76.18–76.50</b>, Cα A 87.91–88.52 / B 79.79–80.06. H2B가 결합하면 H2A-core all-atom pLDDT가 "
        "<b>5/5 모델에서 +0.48 ~ +1.63 상승</b>한다(단량체 대비; Cα 이동은 +0.83 ~ −0.23로 혼합)."))
    st.append(P(
        "<b>계면(≤4.5 Å).</b> <b>접촉 쌍 155–161</b>; 계면 잔기 A 52–54 / B 59–62; 5/5 core 51 A + 58 B 잔기·150쌍; 최소 heavy-atom 2.49–2.73 Å; "
        "최소 backbone 2.69–2.75 Å; salt bridge 3–5 · side-chain polar 5–8 · backbone H-bond 7(5/5). "
        "<b>Fold match.</b> TM A vs 1KX5 C <b>0.772–0.783</b>(target 0.650–0.658; RMSD 1.68–2.17 Å), B vs 1KX5 D <b>0.701–0.710</b>(target 0.723–0.733; "
        "RMSD 1.15–1.43 Å), <b>AB vs 1KX5 C+D 0.759–0.766 / 0.706–0.712</b>(RMSD <b>2.14–2.30 Å</b>, 189–190 aligned). 전역 BLOSUM62 매핑 후 "
        "(A vs C 50/105, B vs D 121/122) AF3 계면은 1KX5 C 계면 잔기 <b>45–46/55</b>, D 계면 잔기 <b>56–58/58</b>을 회복한다. "
        "모델 간 Kabsch Cα RMSD: 전체 1.552–4.416 Å, chain A 0.363–1.801 Å, chain B 1.749–4.069 Å, 5/5 core interface A 0.087–0.240 Å."))
    t9 = [
        ["지표 (COMPLEX, n = 5)", "범위 (min–max)", "비고"],
        ["ipTM / pTM", "<b>0.78–0.79 / 0.74–0.75</b>", "chain pTM A 0.72 / B 0.66"],
        ["A–B pair iPTM / chain iPTM", "0.78–0.79 / 0.78–0.79 (A, B)", "ranking 0.92–0.94; has_clash 0.0"],
        ["<b>PAE minimum A→B / B→A (Å)</b>", "<b>0.81–0.82 / 0.85–0.87</b>", "raw matrix 0.8 / 0.9"],
        ["interface PAE (contact pairs) mean / median", "1.82–1.98 / 1.1–1.2 Å", "cross-chain PAE median 6.2–6.4 Å"],
        ["all-atom pLDDT A / B / 전체", "<b>83.78–84.42</b> / 76.18–76.50 / 79.63–80.10", "Cα A 87.91–88.52 / B 79.79–80.06"],
        ["단량체 대비 all-atom pLDDT 이동", "<b>+0.48 ~ +1.63 (5/5 상승)</b>", "Cα: +0.83 ~ −0.23 (혼합)"],
        ["<b>접촉 쌍 ≤4.5 Å</b>", "<b>155–161</b>", "계면 잔기 A 52–54 / B 59–62; 5/5 core 51 + 58, 150쌍"],
        ["최소 heavy-atom / backbone 거리 (Å)", "2.49–2.73 / 2.69–2.75", "salt 3–5 · polar 5–8 · H-bond 7"],
        ["TM A vs 1KX5 C / B vs 1KX5 D (query)", "0.772–0.783 / 0.701–0.710", "RMSD 1.68–2.17 / 1.15–1.43 Å"],
        ["<b>TM AB vs 1KX5 C+D (query / target)</b>", "<b>0.759–0.766 / 0.706–0.712</b>", "RMSD 2.14–2.30 Å, 189–190 aligned"],
        ["1KX5 C–D 계면 회복 (매핑 후)", "H2A <b>45–46/55</b> · H2B <b>56–58/58</b>", "1KX5 계면 55 C + 58 D, 152쌍"],
        ["Kabsch Cα RMSD (232 Cα / chain A / B)", "1.552–4.416 / 0.363–1.801 / 1.749–4.069 Å", "core interface A 0.087–0.240 Å"],
    ]
    st.append(table_block("9", "AF3 COMPLEX (seed 270002, 106 + 126 aa) — 핵심 지표.", make_table(t9, [132, 140, 134], font_size=6.3, leading=8.8)))
    st.append(figure_block("2", "fig2_fold_comparison_tm_and_plddt.png",
                           "Fold 비교: 템플릿-프리 AF3 H2A core(106 aa) vs AFDB v6 549–654와 PDB 1KX5 히스토 사슬(auth_asym_id). (A) MONO의 1KX5 사슬별 TM, "
                           "(B) 템플릿 제거 전후 TM(0.811 → 0.737–0.777), (C) COMPLEX·DECOY의 1KX5 C+D TM, (D) all-atom pLDDT 이동, (E) Cα pLDDT 이동, "
                           "(F) 1KX5 8사슬 TM. AF3 출력 파생 — Output Terms 적용."))
    st.append(figure_block("3", "fig3_h2a_core_h2b_interface.png",
                           "H2A core–Xenopus H2B 계면 (5모델, seed 270002). (A) PAE heatmap(model 0; 232×232), (B) H2A core 계면 잔기 점유, "
                           "(C) H2B 계면 잔기 점유, (D) 모델별 계면 크기, (E) 1KX5 C–D 결정 계면 잔기 회복, (F) 상호작용 수. AF3 출력 파생 — Output Terms 적용."))

    st += h2("3.5 조성 동일 셔플 H2A DECOY — 붕괴하는 음성 대조군")
    st.append(P(
        "셔플 H2A(106 aa; 진짜 core와 조성 100 % 동일, E1 고정, 서열 일치 7/106 = 6.6 %) + 같은 Xenopus H2B(126 aa), 5모델(seed 270003). "
        "<b>ipTM 0.14–0.23, pTM 0.31–0.36</b>, chain pTM A 0.23–0.25 / B 0.40–0.45, ranking 0.34–0.43, has_clash 0.0(5/5), fraction_disordered 0.28–0.42. "
        "<b>PAE 최솟값 A→B 9.87–12.03 Å / B→A 9.58–11.17 Å</b>(raw 9.9–12.0/9.6–11.2); cross-chain PAE 중앙값 24.9–26.4 Å; <5 Å 0 %; interface PAE 평균 "
        "16.33–19.50 Å(중앙값 16.0–20.05). <b>all-atom pLDDT A 35.10–39.44(풀림) / B 52.48–56.81</b>, Cα A 37.60–42.30. "
        "<b>TM AB vs 1KX5 C+D 0.396–0.506 / 0.370–0.473</b>(RMSD 3.40–4.28 Å), A vs C 0.284–0.340, B vs D 0.570–0.658. "
        "접촉 쌍 <b>59–121</b>(계면 잔기 A 34–55, B 35–53), 최소 heavy-atom <b>1.26–2.48 Å</b>(3/5 모델이 2 Å 미만 — has_clash 0.0인데도), 최소 backbone 2.48–4.51 Å."))
    st.append(P(
        "<b>완전 분리:</b> ipTM 격차 <b>+0.55 ~ +0.65</b>(진짜 0.78–0.79 vs 셔플 0.14–0.23), pTM +0.38 ~ +0.44, PAE 최솟값 0.81–0.87 Å vs 9.58–12.03 Å, "
        "all-atom pLDDT(A) +44.34 ~ +49.32, AB–CD TM 격차 +0.253 ~ +0.370. <b>주의:</b> 풀린 셔플도 비특이 접촉 59–121쌍을 만들므로 <b>거리/접촉수만으로 판정하면 안 된다</b>. "
        "셔플이 풀린 상태이므로 이 대조는 조성/전하 비특이 결합(composition/charge random sticking) 배제용이며, <b>접힌 비-H2A 히스토 폴드(H3/H4/세균 히스톤) 대조군은 여전히 미실행</b>이다."))
    t10 = [
        ["지표", "COMPLEX (진짜 H2A core)", "DECOY (조성 동일 셔플)", "격차"],
        ["ipTM", "<b>0.78–0.79</b>", "<b>0.14–0.23</b>", "+0.55 ~ +0.65"],
        ["pTM", "0.74–0.75", "0.31–0.36", "+0.38 ~ +0.44"],
        ["PAE min A→B / B→A (Å)", "0.81–0.82 / 0.85–0.87", "9.87–12.03 / 9.58–11.17", "분리"],
        ["all-atom pLDDT A / B", "83.78–84.42 / 76.18–76.50", "35.10–39.44 / 52.48–56.81", "A +44.34 ~ +49.32"],
        ["TM AB vs 1KX5 C+D (q / t)", "0.759–0.766 / 0.706–0.712", "0.396–0.506 / 0.370–0.473", "+0.253 ~ +0.370"],
        ["RMSD vs 1KX5 C+D (Å)", "2.14–2.30", "3.40–4.28", "—"],
        ["접촉 쌍 ≤4.5 Å", "155–161", "59–121 (풀린 사슬도 비특이)", "<b>접촉수만으로 판정 금지</b>"],
        ["최소 heavy-atom 거리 (Å)", "2.49–2.73", "1.26–2.48", "—"],
        ["interface PAE mean / median (Å)", "1.82–1.98 / 1.1–1.2", "16.33–19.50 / 16.0–20.05", "—"],
    ]
    st.append(table_block("10", "COMPLEX vs 조성 동일 셔플 DECOY (각 5모델).",
                          make_table(t10, [96, 120, 130, 98], font_size=6.2, leading=8.7)))
    st.append(figure_block("5", "fig5_shuffled_decoy_negative_control.png",
                           "조성 동일 셔플 H2A 대조군(seed 270003) vs 진짜 H2A core 복합체(seed 270002). (A) ipTM·pTM, (B) PAE 최솟값, "
                           "(C) all-atom pLDDT, (D) 접촉 쌍, (E) TM vs 1KX5 C+D, (F) interface PAE·cross-chain PAE 중앙값. "
                           "풀린 셔플은 비특이 접촉은 만들지만 ipTM·PAE·pLDDT·fold TM에서 완전히 분리된다. AF3 출력 파생 — Output Terms 적용."))

    st += h2("3.6 15모델이 확립하는 것과 못 하는 것")
    st.append(P(
        "<b>확립(컴퓨테이션):</b> 106-aa H2A core는 템플릿 없이 H2A-like fold로 접힌다(1KX5 C TM 0.737–0.777; 5/5에서 히스토 class 최상위); "
        "H2B와 함께면 표준 H2A–H2B 이합체 계면을 높은 확신(ipTM 0.78–0.79; PAE 0.81–0.82 Å)으로 형성하고 1KX5 계면 잔기를 대부분 회복한다; "
        "조성 동일 셔플은 인터페이스를 잃는다. "
        "<b>확립 안 됨:</b> CIS 입자로의 cargo 적재, 세균 내 H2B 결합, 염색질 결합/압축, 입자 발사, 생체 내 기능. AF3 확신도는 친화력이 아니고, "
        "가중치는 히스토 fold를 기억할 수 있으며, 단일 seed이고, 원문 대규모 census <b>[미확인]</b>이다."))

    st += h2("3.7 Phase 1 종합 — 순환성 감사 (그림 4)")
    st.append(figure_block("4", "fig4_template_circularity_and_locus.png",
                           "AFDB v6 템플릿 순환성과 침전물 locus 구조. (A) AFDB v6 템플릿 4건(1ID3 C·1U35 G·5Z23 C·2F8N G; 모두 H2A/macroH2A) vs AF3 15모델 템플릿 0, "
                           "(B) 템플릿 제거 전후 H2A TM(0.811 → 0.737–0.777), (C) gene30 도메인 배치(PF13699 73–138 · PF00125 594–662 · H2A core 549–654 → AF3), "
                           "(D) contig 52,488 bp의 CIS 구조 유전자·cargo triad, (E) AFDB v6 pLDDT profile(549–654 79.21 vs 1–548 45.99), "
                           "(F) 히스토 서열 동일성·HMM 판정. Sources: scripts/00_verify_phase1.py, AlphaFold DB(CC BY 4.0), NCBI."))

    # ------------------------------------------------ 4. Discussion
    st += h1("Ⅳ", "4. 논의")
    st += h2("4.1 서열 주장은 살아남고, AFDB 구조 논증은 독립 증거가 아니다")
    st.append(P(
        "서열·프로파일 증거는 이미 진짜 H2A core를 가리킨다(Xenopus H2A 60.5 % identity; PF00125 27.8; PF16211/PF00808 없음; UniParc H2A 주석). "
        "원문 Fig. 2의 AFDB TM 0.81은 4개 H2A 템플릿으로 만든 모델에서 나온 순환 증거다. 템플릿을 끈 AF3 단량체도 H2A fold로 접히고(1KX5 C TM "
        "0.737–0.777; H2B/H3/H4보다 5/5 높음), 이로써 순환 증거를 더 강한(그러나 여전히 파라메트릭 기억 한계가 있는) 결과로 대체한다."))
    st += h2("4.2 H2A–H2B 계면이 가장 유용한 새 관찰이다")
    st.append(P(
        "Xenopus H2B와 함께 AF3는 높은 확신의 이합체를 만든다(ipTM 0.78–0.79; PAE 0.81–0.82 Å; AB–CD TM 0.759–0.766; 1KX5 계면 잔기 82–84 %/97–100 % 회복; "
        "pLDDT 상승). 이는 원문이 미검증으로 남긴 ‘H2B face 보존’(C11)의 구조적 대응물이다. H2A core가 H2B와 결합할 구조적 능력이 있음을 시사하지만, "
        "세균 세포 내에서 실제로 결합한다는 증거는 아니다."))
    st += h2("4.3 조성 동일 셔플은 서열 특이성을 보여준다 — 단, 조건부로")
    st.append(P(
        "조성 동일 셔플은 붕괴한다(ipTM 0.14–0.23; pLDDT(A) 35–39; 풀림). 그러나 풀린 사슬도 비특이 접촉 59–121쌍을 만들므로 접촉 수만으로는 결합을 말할 수 없다. "
        "접힌 비-H2A 히스토 폴드 대조군이 특이성 진술을 더 날카롭게 만들 것이다."))
    st += h2("4.4 결정적 시험은 무엇이어야 하는가")
    st.append(P(
        "<b>1. 생화학:</b> 재조합 gene30(또는 H2A core) + H2B 결합(SEC, ITC/SPR), histone-fold 안정성(CD), CIS 입자로의 cargo 적재(N-말단 signal/secretion assay), "
        "염색질 결합. <b>2. 구조:</b> H2A core:H2B 이합체의 결정/cryo-EM; 전장 gene30 융합의 AF3 모델(준비된 입력, 미실행); 독립 seed 반복; 접힌 비-H2A 히스톤 대조군. "
        "<b>3. 진화:</b> 원문 대규모 화면(94/9/3; 4,528 chain; 7-core 표면)을 공개 코드로 재현."))

    # ------------------------------------------------ 5. Limitations
    st += h1("Ⅴ", "5. 한계 (정직한 자기반증)")
    lims = [
        ("습식 실험 없음.", "in vitro·생체 내 CIS 적재·H2B 결합·염색질 기능·입자 발사는 <b>미검증</b>이다."),
        ("AF3 확신도는 생물학이 아니다.", "pTM·ipTM·pLDDT·PAE는 신뢰도 점수이며 친화력·자유에너지가 아니다."),
        ("파라메트릭 기억.", "useStructureTemplate: false는 <b>입력 템플릿</b>만 차단(출력 템플릿 레코드 0, templates/ 0)하며 AF3 가중치의 히스톤 fold 기억은 제거하지 못한다; MSA도 사용한다."),
        ("음성 대조군은 풀린 상태.", "조성 동일 셔플은 조성/전하 비특이 결합은 배제하지만 <b>접힌</b> 비-H2A 히스토 폴드(H3/H4/세균 히스톤) 대조군이 아니다 — 그 대조군은 <b>여전히 미실행</b>이다."),
        ("단일 seed.", "작업당 다섯 모델은 하나의 seed(270001·270002·270003)에서 나와 독립 생물학적·확률적 반복이 아니다."),
        ("core만 모델링.", "전장 A0A1I2WKQ9(654 aa)와 전장 sediment gene30(686 aa) 입력은 준비됐으나 실행하지 않았다; cargo 적재는 N-말단 eCIS core + 미특성 영역도 포함한다."),
        ("원문 대규모 통계 미재현 [미확인].", "94/9/3, 66,725,340/4,528 화면, 7-core acidic patch 90 %/H2B face 69 %/H3–H4 contact, clam copy 86–89 %·read-pair bridging, ESMFold2 H2B pairing은 재현하지 않았다."),
        ("Profile 불완전.", "spike(PF19267)·eCIS wedge(PF40149)·CIS ATPase(PF30665) 미검출; sheath PF04984 sub-gathering; gene07 ATPase는 일반 AAA+ call이다."),
        ("범위 한정 선행 감사.", "‘0팀’은 2026-12-27 검색한 공개 인덱스에만 해당(X 미검색); 우선권 주장이 아니다."),
        ("의료·농업 조언 아님.", "의료 조언이 아니며 임상·현장 적용을 주장하지 않는다."),
    ]
    for i, (b, t) in enumerate(lims, 1):
        st.append(P(f"<b>{i}. {esc(b)}</b> {t}"))

    # ------------------------------------------------ 6. Conclusion
    st += h1("Ⅵ", "6. 결론")
    st.append(P(
        "Conjecture #270은 심해 CIS locus의 진짜 H2A-core 융합 cargo(gene30, 686 aa; PF13699 73–138 + PF00125 594–662; 52,488 bp contig; 35 ORF)를 지목한다. "
        "그러나 발표된 구조 증거 — AFDB v6 A0A1I2WKQ9의 H2A TM 0.81 — 는 4개 H2A/macroH2A 템플릿(1ID3 C·1U35 G·5Z23 C·2F8N G)을 쓴 <b>순환 증거</b>이며, "
        "UniProt accession은 현재 DELETED이다(RefSeq WP_090445769.1은 active·동일). 템플릿-프리 15모델 AF3 시험에서 106-aa core는 H2A fold로 접히고"
        "(1KX5 C TM 0.737–0.777; 히스톤 중 5/5 1위), Xenopus H2B와 함께면 표준 H2A–H2B 계면을 형성한다(ipTM 0.78–0.79; PAE 0.81–0.82 Å; AB–CD TM 0.759–0.766; "
        "결정 계면 잔기 82–84 %/97–100 % 회복; pLDDT +0.48 ~ +1.63). 조성 동일 셔플 대조군은 붕괴한다(ipTM 0.14–0.23; pLDDT 35–39; PAE 9.6–12.0 Å) — "
        "다만 풀린 사슬의 비특이 접촉(59–121쌍)을 보여 접촉 수만으로는 판정할 수 없음을 확인한다. 이는 <b>가설 생성용 구조 결과</b>이지 cargo 적재·H2B 결합·"
        "염색질 작용의 증거가 아니다. 결정적 시험은 실험이다: H2B 결합, histone-fold 안정성, cargo 적재, 염색질 assay, 구조 결정, 그리고 접힌 비-H2A 히스톤 대조군."))

    # ------------------------------------------------ References
    st += h1("Ⅶ", "참고문헌")
    refs = [
        "[1] Anthropic. Claude Conjectures — Conjecture #270: A deep-sea bacterium may load its contractile injection system with a histone H2A fusion protein. Version 1, 2026-12-17T16:21:40Z (status conjecture/Open; content_sha256 d18951086a9534d358b17b915ca0f70fcd14eddf8db51175dedfdd4c8c8a7449). https://conjectures.claude.com/genome-gazing/270",
        "[2] UniProt Consortium. UniProtKB entry A0A1I2WKQ9 (Inactive/DELETED), UniParc UPI0008EF530F, NCBI RefSeq WP_090445769.1 (Duganella sp. CF458, taxid 1884368, 654 aa).",
        "[3] Varadi M et al. AlphaFold Protein Structure Database in 2024. Nucleic Acids Res 52, D368–D375 (2024). Entry AF-A0A1I2WKQ9-F1-model_v6.",
        "[4] Abramson J et al. Accurate structure prediction of biomolecular interactions with AlphaFold 3. Nature 630, 493–500 (2024). AlphaFold Server: https://alphafoldserver.com",
        "[5] Luger K, Mäder AW, Richmond RK, Sargent DF, Richmond TJ. Crystal structure of the nucleosome core particle at 2.8 Å resolution. Nature 389, 251–260 (1997). PDB 1KX5 (auth chains C/G H2A, D/H H2B, A/E H3, B/F H4).",
        "[6] Mistry J et al. Pfam: The protein families database in 2021. Nucleic Acids Res 49, D412–D419 (2021). PF00125 (Histone), PF16211 (Histone_H2A_C), PF00808 (CBFD_NFYB_HMF), PF13699 (eCIS_core; formerly DUF4157), PF00004, PF04717, PF04965, PF04984, PF19266, PF19268.",
        "[7] Zhang Y, Skolnick J. TM-align: a protein structure alignment algorithm based on the TM-score. Nucleic Acids Res 33, 2302–2309 (2005). Implementation: tmtools 0.3.0.",
        "[8] Hyatt D et al. Pyrodigal (pyrodigal 3.7.1, meta mode); pyhmmer (HMMER3 bindings).",
        "[9] NCBI GenBank TPA record CFAFJS010000015.1 (52,488 bp; GCA_983167995.1; BioProject PRJEB73266; BioSample SAMEA122371820); ENA analysis ERZ23498432.",
        "[10] Liu H. From 270 Claude Conjectures to Eight Questions for Cancer Genetics. Preprint 10.20944/preprints202612.2314.v1 (2026) — whole-270 review, not a #270 audit.",
        "[11] AlphaFold Server Output Terms of Use. https://alphafoldserver.com/output-terms (terms_of_use.md).",
        "[12] Phase 1 audit: research/cis-h2a-270/phase1-audit-2026-12-27.md (2026-12-27 14:54 KST); key numbers re-derived in this package by scripts/00_verify_phase1.py.",
    ]
    for r in refs:
        st.append(P(esc(r), "ref"))

    # ------------------------------------------------ Appendix A
    st.append(PageBreak())
    st += h1("A", "부록 A — 모델별 표 (15모델: MONO 5 + COMPLEX 5 + DECOY 5; results/af3_15model_table.csv)")
    st.append(P(
        "각 행 = AF3 모델 1개. pLDDT = all-atom 평균(all / A / B) 및 Cα 평균 A. 단위 Å. A–B PAE = chain_pair_pae_min[0][1], B–A = [1][0]. "
        "TM AB–CD q/t = 연결한 AB vs 1KX5 C+D의 query/target 정규화 TM. 모든 값은 scripts/01_analyze_af3_15models.py가 AF3 원자료에서 재계산.", "small"))
    a_rows = [
        ["Job", "m", "Seed", "ipTM", "pTM", "pTM A/B", "A–B ipTM", "PAE A→B", "PAE B→A", "all-atom pLDDT all / A / B", "Cα A", "쌍 ≤4.5 Å", "잔기 A/B", "TM AB–CD q/t"],
        ["MONO", "0", "270001", "—", "0.70", "0.70/—", "—", "—", "—", "82.79 / 82.79 / —", "87.69", "—", "—", "—"],
        ["MONO", "1", "270001", "—", "0.70", "0.70/—", "—", "—", "—", "82.35 / 82.35 / —", "87.21", "—", "—", "—"],
        ["MONO", "2", "270001", "—", "0.70", "0.70/—", "—", "—", "—", "82.36 / 82.36 / —", "87.30", "—", "—", "—"],
        ["MONO", "3", "270001", "—", "0.70", "0.70/—", "—", "—", "—", "82.82 / 82.82 / —", "87.76", "—", "—", "—"],
        ["MONO", "4", "270001", "—", "0.70", "0.70/—", "—", "—", "—", "83.30 / 83.30 / —", "88.14", "—", "—", "—"],
        ["COMPLEX", "0", "270002", "0.79", "0.75", "0.72/0.66", "0.79", "0.81", "0.85", "80.10 / 84.42 / 76.50", "88.52", "155", "52/60", "0.761/0.708"],
        ["COMPLEX", "1", "270002", "0.79", "0.74", "0.72/0.66", "0.79", "0.81", "0.86", "79.72 / 83.91 / 76.24", "88.02", "161", "53/62", "0.759/0.706"],
        ["COMPLEX", "2", "270002", "0.78", "0.74", "0.72/0.66", "0.78", "0.81", "0.86", "79.70 / 83.88 / 76.22", "87.93", "157", "54/59", "0.766/0.712"],
        ["COMPLEX", "3", "270002", "0.79", "0.74", "0.72/0.66", "0.79", "0.82", "0.87", "79.77 / 83.98 / 76.28", "88.10", "159", "53/62", "0.761/0.708"],
        ["COMPLEX", "4", "270002", "0.78", "0.74", "0.72/0.66", "0.78", "0.82", "0.86", "79.63 / 83.78 / 76.18", "87.91", "157", "52/60", "0.762/0.709"],
        ["DECOY", "0", "270003", "0.23", "0.36", "0.23/0.45", "0.23", "9.87", "9.82", "48.93 / 39.44 / 56.81", "42.30", "80", "41/40", "0.429/0.402"],
        ["DECOY", "1", "270003", "0.18", "0.34", "0.23/0.42", "0.18", "10.49", "9.58", "46.14 / 36.75 / 53.93", "39.48", "101", "53/51", "0.396/0.370"],
        ["DECOY", "2", "270003", "0.14", "0.31", "0.23/0.40", "0.14", "11.97", "11.17", "44.59 / 35.10 / 52.48", "37.60", "121", "55/53", "0.500/0.469"],
        ["DECOY", "3", "270003", "0.15", "0.33", "0.24/0.42", "0.15", "12.03", "10.26", "46.19 / 36.24 / 54.45", "38.92", "59", "34/35", "0.450/0.421"],
        ["DECOY", "4", "270003", "0.17", "0.33", "0.25/0.41", "0.17", "10.70", "10.66", "46.04 / 35.75 / 54.59", "38.22", "115", "50/50", "0.506/0.473"],
    ]
    st.append(table_block("A1", "AF3 15모델 — 신뢰도·pLDDT·계면·TM.",
                          make_table(a_rows, [38, 11, 30, 20, 20, 34, 26, 26, 26, 74, 24, 24, 24, 34], font_size=5.4, leading=7.4, pad_lr=1.6,
                                     top_pad=1.2, bottom_pad=1.2),
                          note="• MONO의 all-atom pLDDT all = A(동일 사슬). • COMPLEX·DECOY의 ‘A/B’ 쌍 값은 chain A / chain B 순서. • 더 많은 지표(Cα all/B, min 거리, salt bridge, interface PAE, Kabsch RMSD, 1KX5 사슬별 TM)는 results/af3_15model_table.csv/.json 및 af3_summary.json."))

    # Appendix B
    st += h1("B", "부록 B — 주장별 판정")
    b_rows = [
        ["#", "주장 (출처)", "이 감사의 증거", "판정"],
        ["1", "52.5-kb contig가 CIS를 인코딩 (C1)", "CFAFJS010000015.1 52,488 bp; 35 ORF(+); tube PF19266 166.4, baseplate V 66.4, gp25 61.5, TMP 314.0, AAA+ 137.3; sheath 26.2 sub-gathering; spike/wedge/CIS-ATPase·tail fibre 미검출", "<b>대체로 지지</b>(일부 CIS 성분 약함/부재)"],
        ["2", "3개의 연속 DUF4157 cargo 유전자 (C2)", "gene29/30/31 모두 PF13699(36.1/36.3/36.3), 684/686/895 aa", "<b>지지</b>"],
        ["3", "N-말단 57–65 % identity (C3)", "first 200 aa: 63.6 / 61.5 / 58.8 %", "<b>지지</b>"],
        ["4", "가운데 단백질에 H2A core; Xenopus H2A와 48/85 (C4)", "gene30 PF00125 594–662; 52/86 = 60.5 %(BLOSUM62 local); PF13699 73–138", "<b>지지</b>(정렬 parameter 차이)"],
        ["5", "GC3 균일 (C5)", "whole 0.3115; 0.3103 / 0.3191", "<b>지지</b>"],
        ["6", "read-pair bridging; clam copies 86–89 % (C6)", "재실행 안 함", "<b>[미확인]</b>"],
        ["7", "94 / 9 / 3문; GC3 0.32–0.95 (C7)", "재실행 안 함", "<b>[미확인]</b>"],
        ["8", "AFDB 66.7M/4,528 화면; 549–654 TM 0.81 (C8)", "TM 0.811/0.678·95 aligned 재현 — 그러나 AFDB는 <b>4개 H2A 템플릿</b>(1ID3 C·1U35 G·5Z23 C·2F8N G) 사용 → <b>순환</b>; 66.7M 화면 미재현", "<b>순환 증거</b>; 화면 <b>[미확인]</b>"],
        ["9", "1KX5 C 비교; A0A1I2WKQ9는 654 aa (C9)", "1KX5 C = Xenopus H2A.1(P06897); 654 aa AFDB 존재; <b>UniProt Inactive/DELETED</b>; RefSeq WP_090445769.1 active·100 % 동일", "<b>지지 + accession 상태 정정</b>"],
        ["10", "7-core acidic patch 90 % / H2B face 69 % / H3–H4 contact (C10)", "재실행 안 함", "<b>[미확인]</b>"],
        ["11", "H2B pairing 모델링(ESMFold2), untested (C11)", "템플릿-프리 AF3 + Xenopus H2B: ipTM 0.78–0.79; PAE 0.81–0.82 Å; AB–CD TM 0.759–0.766; 1KX5 계면 45–46/55·56–58/58; pLDDT +0.48~+1.63; 셔플 대조 ipTM 0.14–0.23", "<b>구조 지지(컴퓨테이션)</b>; 습식 결합 증명 아님"],
        ["12", "‘선행 감사 0팀’", "2026-12-27 검색 공개 인덱스 0팀(X 미검색)", "<b>범위 한정 진술만</b>(우선권 주장 아님)"],
        ["13", "템플릿-프리 H2A fold (이 감사)", "106-aa MONO TM 0.737–0.777 to 1KX5 C, 히스톤 중 5/5 최상위; vs AFDB 0.792–0.823; 템플릿 기반 0.811 대비 −0.074", "<b>지지(컴퓨테이션)</b> — 파라메트릭 기억 한계"],
    ]
    st.append(table_block("B1", "이 감사가 지지·한정·열어 둔 것.",
                          make_table(b_rows, [14, 96, 238, 62], font_size=6.1, leading=8.6)))

    # Appendix C
    st += h1("C", "부록 C — 패키지 파일")
    files = [
        ["경로", "내용"],
        ["MANUSCRIPT.md · MANUSCRIPT_KO.pdf", "영문 원고 · 국문 원고 PDF (이 문서)"],
        ["README.md · CITATION.cff · NOTICE.md · LICENSE · LICENSE-DATA · terms_of_use.md", "패키지 메타·인용·출처·AI 협업 고지·라이선스·AF3 약관"],
        ["inputs/", "실행 AF3 입력 JSON 3종(MONO·COMPLEX·DECOY) · CIS270_sequences_verified.fasta · CIS270_sequence_metadata.json · AF3_INPUT_MANIFEST.json · README_inputs.md"],
        ["scripts/00_verify_phase1.py", "Phase 1 재검증 → results/phase1_verification.json, phase1_contig_genes.tsv"],
        ["scripts/01_analyze_af3_15models.py", "15모델 전 지표 → results/af3_15model_table.csv/.json, af3_summary.json, verified_numbers.json"],
        ["scripts/02 · 03 · 04 · 05 · 06", "그림 1 · 2 · 3 · 4 · 5 (300 dpi PNG + PDF)"],
        ["scripts/07_build_ko_pdf.py", "이 PDF 빌드"],
        ["scripts/README.md · requirements.txt", "스크립트 노트 · 의존성"],
        ["results/", "표·요약·검증 수치(SHA-256) · Phase 1 재검증 JSON · contig gene table"],
        ["figures/", "fig1_af3_template_free_15models · fig2_fold_comparison_tm_and_plddt · fig3_h2a_core_h2b_interface · fig4_template_circularity_and_locus · fig5_shuffled_decoy_negative_control (각 .png/.pdf)"],
    ]
    st.append(table_block("C1", "패키지 파일 일람. AF3 원자료(mmCIF·full-data JSON·PAE·MSA)는 재배포하지 않는다(AlphaFold Server Output Terms of Use).",
                          make_table(files, [170, CONTENT_W - 170], font_size=6.3, leading=8.7)))
    st.append(Spacer(1, 8))
    st.append(P(
        f"<b>업데이트: {UPDATE_TS}</b> · 버전 {VERSION} · 길보다 (Gilboda, @gilboda1), Ph.D. · ORCID 0009-0007-7658-6561 · "
        "로컬 프리프린트 패키지 (local build pending release / DOI pending · 원격 push 없음) · AF3 출력은 AlphaFold Server Output Terms of Use 적용 · 의료 조언 아님.", "small"))

    return st


def main():
    story = build_story()
    doc = PaperDoc(PKG_PDF)
    doc.build(story)
    print("wrote", PKG_PDF)


if __name__ == "__main__":
    main()
