"""Build the deterministic results, scalar figure, and white-paper PDF."""

from __future__ import annotations

import html
import re
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    HRFlowable,
    Image,
    KeepTogether,
    PageBreak,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
)


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from muon_audit import curvature, gradient, objective, write_results  # noqa: E402


def build_figure() -> None:
    pi = np.pi
    y = np.linspace(0.0, 2.0 * pi, 700)
    f = objective(y)
    base = float(objective(pi))
    g = float(gradient(pi))
    h = float(curvature(pi))
    local_model = base + g * (y - pi) + 0.5 * h * (y - pi) ** 2

    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.4), constrained_layout=True)
    ax = axes[0]
    ax.plot(y, f, color="#155e75", lw=2.8, label="True objective f(y)")
    ax.plot(y, local_model, color="#c2410c", lw=2.2, ls="--", label="Taylor quadratic at x = π")
    ax.scatter([0.0], [0.0], s=50, color="#155e75", zorder=4)
    ax.scatter([0.0], [float(local_model[0])], s=55, color="#c2410c", zorder=4)
    ax.axhline(0.0, color="#64748b", lw=0.8)
    ax.set_xlabel("y")
    ax.set_ylabel("objective / proposed upper model")
    ax.set_title("A pointwise Hessian is not a global bound")
    ax.set_xlim(0, 2 * pi)
    ax.grid(alpha=0.22)
    ax.legend(frameon=False, loc="upper center")
    ax.annotate(
        "at y = 0, model = 1 − π²/4 < 0 = f(0)",
        xy=(0.03, float(local_model[0])),
        xytext=(0.52, -2.0),
        arrowprops={"arrowstyle": "->", "color": "#7c2d12"},
        fontsize=9,
        color="#7c2d12",
    )

    ax = axes[1]
    vals = [float(objective(pi)), float(objective(-pi)), 0.0]
    bars = ax.bar(
        ["before\n x = π", "after\n x = −π", "Theorem 4\nclaimed bound"],
        vals,
        color=["#155e75", "#155e75", "#c2410c"],
        width=0.58,
    )
    ax.set_ylabel("objective gap f(x) − f*")
    ax.set_title("The prescribed one-step update")
    ax.grid(axis="y", alpha=0.22)
    ax.set_axisbelow(True)
    ax.bar_label(bars, labels=["π²/2 + 1", "π²/2 + 1", "0"], padding=4, fontsize=9)
    ax.text(0.5, 0.92, "η = 2π maps π → −π", transform=ax.transAxes, ha="center", color="#334155")
    ax.set_ylim(0, max(vals) * 1.22)

    fig.suptitle("Exact scalar witness for the global-inequality failure", fontsize=14, weight="bold")
    fig.savefig(ROOT / "figures" / "scalar_counterexample.png", dpi=190, facecolor="white")
    plt.close(fig)


def latex_plain(source: str) -> str:
    """Convert the paper's compact TeX notation to readable Unicode text."""
    s = source.strip()
    s = re.sub(r"\\(?:begin|end)\{aligned\}", "", s)
    s = re.sub(r"\\(?:begin|end)\{(?:cases|array)\}[^\n]*", "", s)
    s = re.sub(r"\\text\{([^{}]*)\}|\\mathrm\{([^{}]*)\}|\\operatorname\{([^{}]*)\}",
               lambda m: next((part for part in m.groups() if part is not None), ""), s)
    s = re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}", r"(\1)/(\2)", s)
    replacements = {
        r"\lambda": "λ", r"\max": "max", r"\min": "min",
        r"\mu": "μ", r"\beta": "β", r"\alpha": "α",
        r"\eta": "η", r"\pi": "π", r"\nabla": "∇", r"\otimes": "⊗",
        r"\succ": "≻", r"\preceq": "⪯", r"\ge": "≥", r"\le": "≤",
        r"\ne": "≠", r"\in": "∈", r"\sup": "sup", r"\inf": "inf",
        r"\mathbb{R}": "R", r"\mathbb{R}^d": "R^d", r"\top": "ᵀ",
        r"\star": "*", r"\ast": "*", r"\cdot": "·", r"\;": " ",
        r"\,": " ", r"\quad": "  ", r"\left": "", r"\right": "",
        r"\bigl": "", r"\bigr": "", r"\Bigl": "", r"\Bigr": "",
        r"\|": "||", r"\|": "||", r"\{": "{", r"\}": "}",
        r"\infty": "∞", r"\approx": "≈", r"\times": "×", r"\operatorname": "",
    }
    for old, new in replacements.items():
        s = s.replace(old, new)
    s = s.replace("\\\\", "  ").replace("&", "")
    s = s.replace("\\[", "").replace("\\]", "").replace("\\(", "").replace("\\)", "")
    s = s.replace("\\displaystyle", "").replace("\\frac", "")
    s = re.sub(r"\\(?:mathcal|mathbf|boldsymbol|mathrm|text|mathbb)\s*", "", s)
    s = s.replace("{", "").replace("}", "")
    s = re.sub(r"\\[a-zA-Z]+", "", s)
    return s.strip()


def register_fonts() -> tuple[str, str, str]:
    regular = font_manager.findfont("DejaVu Sans")
    bold = font_manager.findfont(font_manager.FontProperties(family="DejaVu Sans", weight="bold"))
    italic = font_manager.findfont(font_manager.FontProperties(family="DejaVu Sans", style="oblique"))
    pdfmetrics.registerFont(TTFont("AuditSans", regular))
    pdfmetrics.registerFont(TTFont("AuditSans-Bold", bold))
    pdfmetrics.registerFont(TTFont("AuditSans-Italic", italic))
    pdfmetrics.registerFontFamily("AuditSans", normal="AuditSans", bold="AuditSans-Bold", italic="AuditSans-Italic")
    return "AuditSans", "AuditSans-Bold", "AuditSans-Italic"


def build_pdf() -> None:
    regular, bold, italic = register_fonts()
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(
        name="AuditTitle", parent=styles["Title"], fontName=bold, fontSize=23,
        leading=28, textColor=colors.HexColor("#123246"), alignment=TA_LEFT,
        spaceAfter=9,
    ))
    styles.add(ParagraphStyle(
        name="AuditH2", parent=styles["Heading2"], fontName=bold, fontSize=15,
        leading=19, textColor=colors.HexColor("#155e75"), spaceBefore=14, spaceAfter=7,
        keepWithNext=True,
    ))
    styles.add(ParagraphStyle(
        name="AuditH3", parent=styles["Heading3"], fontName=bold, fontSize=11.5,
        leading=15, textColor=colors.HexColor("#334155"), spaceBefore=10, spaceAfter=5,
        keepWithNext=True,
    ))
    styles.add(ParagraphStyle(
        name="AuditBody", parent=styles["BodyText"], fontName=regular, fontSize=9.2,
        leading=13.2, alignment=TA_JUSTIFY, textColor=colors.HexColor("#1f2937"),
        spaceAfter=7,
    ))
    styles.add(ParagraphStyle(
        name="AuditMeta", parent=styles["BodyText"], fontName=regular, fontSize=9,
        leading=12, textColor=colors.HexColor("#475569"), spaceAfter=12,
    ))
    styles.add(ParagraphStyle(
        name="AuditBullet", parent=styles["BodyText"], fontName=regular, fontSize=9.1,
        leading=12.6, leftIndent=15, firstLineIndent=-9, spaceAfter=4,
    ))
    styles.add(ParagraphStyle(
        name="AuditEquation", parent=styles["Code"], fontName=regular, fontSize=8.6,
        leading=12, leftIndent=13, rightIndent=8, backColor=colors.HexColor("#f1f5f9"),
        borderColor=colors.HexColor("#cbd5e1"), borderWidth=0.45, borderPadding=6,
        spaceBefore=3, spaceAfter=8,
    ))
    styles.add(ParagraphStyle(
        name="AuditSmall", parent=styles["BodyText"], fontName=regular, fontSize=8,
        leading=10, textColor=colors.HexColor("#475569"),
    ))

    def inline_markup(text: str) -> str:
        text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1 (\2)", text)
        text = re.sub(r"`([^`]+)`", r"<font name='AuditSans-Bold'>\1</font>", text)
        text = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", text)
        text = re.sub(r"\*([^*]+)\*", r"<i>\1</i>", text)
        text = text.replace("\\(", "").replace("\\)", "")
        return latex_plain(text)

    def on_page(canvas, doc):
        canvas.saveState()
        width, height = letter
        canvas.setStrokeColor(colors.HexColor("#cbd5e1"))
        canvas.setLineWidth(0.55)
        canvas.line(0.72 * inch, 0.59 * inch, width - 0.72 * inch, 0.59 * inch)
        canvas.setFont(regular, 7.5)
        canvas.setFillColor(colors.HexColor("#64748b"))
        canvas.drawString(0.73 * inch, 0.40 * inch, "JAMES PAUL JACKSON  ·  MUON CONVERGENCE AUDIT  ·  v1.0.0")
        canvas.drawRightString(width - 0.73 * inch, 0.40 * inch, f"{doc.page}")
        canvas.restoreState()

    story = []
    lines = (ROOT / "WHITE_PAPER_v1.0.0.md").read_text(encoding="utf-8").splitlines()
    in_code = False
    code_lines: list[str] = []
    in_math = False
    math_lines: list[str] = []
    paragraph_lines: list[str] = []

    def flush_paragraph() -> None:
        nonlocal paragraph_lines
        if paragraph_lines:
            txt = " ".join(line.strip() for line in paragraph_lines)
            story.append(Paragraph(inline_markup(html.escape(txt, quote=False).replace("&lt;b&gt;", "<b>").replace("&lt;/b&gt;", "</b>").replace("&lt;i&gt;", "<i>").replace("&lt;/i&gt;", "</i>")), styles["AuditBody"]))
            paragraph_lines = []

    for raw in lines:
        line = raw.rstrip()
        if line.startswith("```"):
            flush_paragraph()
            if in_code:
                story.append(Preformatted("\n".join(code_lines), styles["AuditEquation"], maxLineLength=96))
                code_lines = []
                in_code = False
            else:
                in_code = True
            continue
        if in_code:
            code_lines.append(line)
            continue
        if "\\[" in line or in_math:
            flush_paragraph()
            if not in_math:
                in_math = True
                line = line.split("\\[", 1)[1]
            if "\\]" in line:
                math_lines.append(line.split("\\]", 1)[0])
                converted = "\n".join(latex_plain(x) for x in math_lines if x.strip())
                story.append(Preformatted(converted, styles["AuditEquation"], maxLineLength=100))
                math_lines = []
                in_math = False
            elif line.strip():
                math_lines.append(line)
            continue
        if not line.strip():
            flush_paragraph()
            continue
        if line.startswith("!["):
            flush_paragraph()
            match = re.search(r"\]\(([^)]+)\)", line)
            if match:
                image_path = (ROOT / match.group(1)).resolve()
                if image_path.exists():
                    img = Image(str(image_path), width=6.65 * inch, height=2.62 * inch)
                    img.hAlign = "CENTER"
                    story.append(Spacer(1, 4))
                    story.append(img)
                    story.append(Spacer(1, 8))
            continue
        if line.startswith("# "):
            flush_paragraph()
            story.append(Paragraph(inline_markup(html.escape(line[2:], quote=False)), styles["AuditTitle"]))
            continue
        if line.startswith("## "):
            flush_paragraph()
            story.append(Paragraph(inline_markup(html.escape(line[3:], quote=False)), styles["AuditH2"]))
            continue
        if line.startswith("### "):
            flush_paragraph()
            story.append(Paragraph(inline_markup(html.escape(line[4:], quote=False)), styles["AuditH3"]))
            continue
        if line == "---":
            flush_paragraph()
            story.append(HRFlowable(width="100%", color=colors.HexColor("#cbd5e1"), thickness=0.6, spaceBefore=4, spaceAfter=7))
            continue
        if line.startswith("- "):
            flush_paragraph()
            txt = inline_markup(html.escape(line[2:], quote=False))
            story.append(Paragraph("• " + txt, styles["AuditBullet"]))
            continue
        if line.startswith("> "):
            flush_paragraph()
            story.append(Paragraph(inline_markup(html.escape(line[2:], quote=False)), styles["AuditMeta"]))
            continue
        paragraph_lines.append(line)
    flush_paragraph()

    pdf = ROOT / "WHITE_PAPER_v1.0.0.pdf"
    doc = SimpleDocTemplate(
        str(pdf), pagesize=letter, rightMargin=0.72 * inch, leftMargin=0.72 * inch,
        topMargin=0.68 * inch, bottomMargin=0.78 * inch,
        title="Independent Mathematical Audit of Muon Convergence Theory",
        author="James Paul Jackson",
        subject="Proof audit of arXiv:2605.13079v1",
    )
    doc.build(story, onFirstPage=on_page, onLaterPages=on_page)


def main() -> None:
    for folder in ("figures", "results"):
        (ROOT / folder).mkdir(parents=True, exist_ok=True)
    write_results(ROOT / "results" / "synthetic_verification.json")
    build_figure()
    build_pdf()
    print(f"Built {ROOT / 'results' / 'synthetic_verification.json'}")
    print(f"Built {ROOT / 'figures' / 'scalar_counterexample.png'}")
    print(f"Built {ROOT / 'WHITE_PAPER_v1.0.0.pdf'}")


if __name__ == "__main__":
    main()
