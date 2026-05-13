from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm, cm
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, PageBreak, KeepTogether
)
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Circle, Polygon
from reportlab.graphics.charts.barcharts import VerticalBarChart
from reportlab.graphics import renderPDF
from reportlab.lib.colors import HexColor, Color
import reportlab.lib.colors as rlcolors

# ── Brand Palette ──────────────────────────────────────────────────────────────
NAVY      = HexColor('#0B1F4A')   # StockEdge deep navy
GOLD      = HexColor('#D4A017')   # premium gold
SKY       = HexColor('#1F7AE0')   # SE brand blue
LIGHT_BG  = HexColor('#F5F7FB')   # page tint
WHITE     = colors.white
DARK_GRAY = HexColor('#2C3E50')
MID_GRAY  = HexColor('#7F8C8D')
LIGHT_GRAY= HexColor('#ECF0F1')
RED_RISK  = HexColor('#E74C3C')
AMBER_RISK= HexColor('#F39C12')
GREEN_RISK= HexColor('#27AE60')
TEAL      = HexColor('#1ABC9C')
PURPLE    = HexColor('#8E44AD')

W, H = A4  # 595 x 842 pts

# ── Smallcase Master Data ──────────────────────────────────────────────────────
CASES = [
    {
        "name": "SE Mother Stocks",
        "category": "Long-Term Wealth",
        "cat_color": TEAL,
        "objective": "Capital preservation + steady compounding via fundamentally strong, high-conviction companies",
        "investor_type": "Conservative long-term investor",
        "risk": "Moderate",
        "risk_color": AMBER_RISK,
        "horizon": "3–5+ Years",
        "horizon_color": GREEN_RISK,
        "mktcap": "100% Large Cap",
        "sector": "Diversified (12 sectors)",
        "strategy": "Quality + Value",
        "min_invest": "Login to view",
        "sub_fee": "₹6,000/yr",
        "volatility": "Low–Medium",
        "vol_color": AMBER_RISK,
        "rebalance": "Monthly",
        "mkt_condition": "All-weather",
        "return_potential": "12–16% CAGR",
        "drawdown": "Moderate; quality stocks limit downside",
        "sip_lump": "Both; SIP preferred",
        "tax": "Long-term CGT (>1 yr) — tax efficient; LTCG 10% above ₹1 L",
        "differentiator": "12 high-conviction 'Mother' companies with thriving subsidiaries; weighted allocation",
        "persona": "Salaried professional, first-time equity investor, retiree planning capital protection",
        "alternatives": "Nifty50 Momentum Top 10",
        "stocks": 12,
    },
    {
        "name": "SE Momentum Nifty50 Top 10",
        "category": "Momentum",
        "cat_color": SKY,
        "objective": "Outperform Nifty50 by rotating into top 10 momentum leaders within the index",
        "investor_type": "Growth-oriented investor comfortable with monthly rebalancing",
        "risk": "Moderate",
        "risk_color": AMBER_RISK,
        "horizon": "2–3+ Years",
        "horizon_color": AMBER_RISK,
        "mktcap": "100% Large Cap",
        "sector": "Top momentum sectors (auto, IT, BFSI, etc.)",
        "strategy": "Quant Momentum",
        "min_invest": "~₹1,01,348",
        "sub_fee": "₹12,000/yr",
        "volatility": "Medium",
        "vol_color": AMBER_RISK,
        "rebalance": "Monthly",
        "mkt_condition": "Bullish / Sideways",
        "return_potential": "16–22% CAGR (backtested)",
        "drawdown": "Lower than mid/small-cap momentum; large-cap cushion",
        "sip_lump": "Lump sum preferred; SIP viable",
        "tax": "Frequent rebalancing triggers short-term CGT; tax drag possible — hold for full cycle",
        "differentiator": "Pure rules-based; equal-weight (10% each) — no manager bias; winners run longer",
        "persona": "Market-aware investor, 2–5 yr wealth builder, HNI portfolio complement",
        "alternatives": "SE Momentum N200 Top 10",
        "stocks": 10,
    },
    {
        "name": "SE Momentum Nifty Next 50 Top 10",
        "category": "Momentum",
        "cat_color": SKY,
        "objective": "Capture tomorrow's blue-chips by targeting top momentum stocks in Nifty Next 50",
        "investor_type": "Aggressive growth investor with higher risk appetite",
        "risk": "High",
        "risk_color": RED_RISK,
        "horizon": "2–4 Years",
        "horizon_color": AMBER_RISK,
        "mktcap": "100% Large-Mid Cap (Next 50)",
        "sector": "Emerging sector leaders",
        "strategy": "Quant Momentum",
        "min_invest": "Login to view",
        "sub_fee": "₹12,000/yr",
        "volatility": "High",
        "vol_color": RED_RISK,
        "rebalance": "Monthly",
        "mkt_condition": "Bullish",
        "return_potential": "18–25% CAGR (backtested)",
        "drawdown": "Higher drawdowns; Next50 stocks more volatile",
        "sip_lump": "Lump sum preferred; SIP viable over 2+ yr",
        "tax": "Short-term CGT likely on frequent rebalancing; plan for tax drag",
        "differentiator": "Future blue-chip pipeline; identifies rising stars before they enter Nifty50",
        "persona": "35–50 yr professional with 10+ yr horizon, aggressive MF investor seeking direct equity alpha",
        "alternatives": "SE Momentum N200 Top 10",
        "stocks": 10,
    },
    {
        "name": "SE Momentum Nifty200 Top 10",
        "category": "Momentum",
        "cat_color": SKY,
        "objective": "Balanced broad-market momentum — best of large + large-mid universe",
        "investor_type": "Balanced investor seeking systematic outperformance across cap sizes",
        "risk": "High",
        "risk_color": RED_RISK,
        "horizon": "2–4 Years",
        "horizon_color": AMBER_RISK,
        "mktcap": "Large + Large-Mid Cap blend",
        "sector": "Cross-sector top performers",
        "strategy": "Quant Momentum",
        "min_invest": "~₹60,975",
        "sub_fee": "₹12,000/yr",
        "volatility": "High",
        "vol_color": RED_RISK,
        "rebalance": "Monthly",
        "mkt_condition": "Bullish / Sideways",
        "return_potential": "18–24% CAGR (backtested)",
        "drawdown": "Higher but diversified across 200-stock universe reduces concentration risk",
        "sip_lump": "Both; SIP smooths entry cost",
        "tax": "Short-term CGT on rebalancing; consider total return net of taxes",
        "differentiator": "Largest ruleset screened; N200 universe gives broader opportunity set vs N50/NN50",
        "persona": "Diversification-seeking investor, mutual fund switcher wanting direct equity exposure",
        "alternatives": "SE Momentum N500 Top 10",
        "stocks": 10,
    },
    {
        "name": "SE Momentum Nifty500 Top 10",
        "category": "High-Growth",
        "cat_color": PURPLE,
        "objective": "Maximise alpha by accessing entire Nifty500 — highest growth potential across all caps",
        "investor_type": "Aggressive investor with high risk tolerance and long horizon",
        "risk": "High",
        "risk_color": RED_RISK,
        "horizon": "3–5 Years",
        "horizon_color": GREEN_RISK,
        "mktcap": "Large + Mid + Small Cap blend",
        "sector": "Highest-momentum sectors across full market",
        "strategy": "Quant Momentum",
        "min_invest": "~₹3,20,637",
        "sub_fee": "₹12,000/yr",
        "volatility": "High",
        "vol_color": RED_RISK,
        "rebalance": "Monthly",
        "mkt_condition": "Bullish",
        "return_potential": "20–28% CAGR (backtested)",
        "drawdown": "Highest drawdown potential; mid/small exposure amplifies swings",
        "sip_lump": "Lump sum in corrections; SIP over 3+ yr",
        "tax": "Frequent rebalancing = STCG; plan for 20% tax on gains <1 yr",
        "differentiator": "Widest universe (500 stocks); captures momentum across all market caps including mid & small",
        "persona": "HNI / experienced investor, PMS alternative seeker, 5+ yr horizon, high conviction in data-driven approach",
        "alternatives": "SE Momentum N200 Top 10",
        "stocks": 10,
    },
    {
        "name": "SE ETF Dynamic Wealth Allocation",
        "category": "Defensive / Thematic",
        "cat_color": GREEN_RISK,
        "objective": "All-weather wealth creation via dynamic allocation across equities, Gold & LiquidBees",
        "investor_type": "Risk-averse investor seeking growth with downside protection",
        "risk": "Low–Moderate",
        "risk_color": GREEN_RISK,
        "horizon": "1–3 Years",
        "horizon_color": AMBER_RISK,
        "mktcap": "ETF-based (index + Gold + Liquid)",
        "sector": "Multi-asset (Equity ETFs, Gold ETF, Liquid ETF)",
        "strategy": "Dynamic Asset Allocation",
        "min_invest": "~₹379",
        "sub_fee": "₹3,000/yr",
        "volatility": "Medium",
        "vol_color": AMBER_RISK,
        "rebalance": "Monthly",
        "mkt_condition": "All-weather (Bullish / Bearish / Sideways)",
        "return_potential": "10–14% CAGR (risk-adjusted)",
        "drawdown": "Lowest drawdown; Gold/Liquid acts as buffer during equity corrections",
        "sip_lump": "Both; SIP ideal for beginners; low min amount enables micro-SIP",
        "tax": "ETF-based = pass-through taxation; Gold ETF taxed as debt; equity ETF LTCG @ 10%",
        "differentiator": "Only multi-asset smallcase; adapts to market cycles; lowest entry (₹379); beginner-friendly",
        "persona": "Beginner investor, capital preserver, investor nervous about pure equity, NRI seeking low-risk India exposure",
        "alternatives": "SE Mother Stocks",
        "stocks": "ETFs",
    },
]


def make_cover_page(canvas_obj, doc):
    """Draw a premium cover page."""
    c = canvas_obj
    # Full-bleed navy background
    c.setFillColor(NAVY)
    c.rect(0, 0, W, H, fill=1, stroke=0)

    # Gold accent bar top
    c.setFillColor(GOLD)
    c.rect(0, H - 8, W, 8, fill=1, stroke=0)

    # Diagonal geometric accent
    c.setFillColorRGB(1, 1, 1, 0.03)
    from reportlab.graphics.shapes import Drawing
    c.setFillColor(HexColor('#FFFFFF'))
    c.setFillAlpha(0.04)
    c.setStrokeAlpha(0)

    # Large circle watermark
    c.setFillColor(HexColor('#1F4A8A'))
    c.circle(W - 30, 80, 260, fill=1, stroke=0)
    c.setFillColor(HexColor('#162E6A'))
    c.circle(W - 30, 80, 200, fill=1, stroke=0)

    # SEBI badge
    c.setFillColor(GOLD)
    c.roundRect(30, H - 55, 190, 35, 5, fill=1, stroke=0)
    c.setFillColor(NAVY)
    c.setFont('Helvetica-Bold', 8)
    c.drawString(40, H - 38, 'SEBI Registered Research Analyst')
    c.setFont('Helvetica', 7)
    c.drawString(40, H - 50, 'INH300007493  |  Stockedge Fintech Pvt Ltd')

    # Logo area
    c.setFillColor(WHITE)
    c.setFont('Helvetica-Bold', 32)
    c.drawString(40, H - 130, 'StockEdge')
    c.setFillColor(GOLD)
    c.setFont('Helvetica', 14)
    c.drawString(40, H - 152, 'Investment Intelligence Platform')

    # Gold separator line
    c.setStrokeColor(GOLD)
    c.setLineWidth(2)
    c.line(40, H - 170, 200, H - 170)

    # Main title block
    c.setFillColor(WHITE)
    c.setFont('Helvetica-Bold', 36)
    c.drawString(40, H - 260, 'Smallcase')
    # Two-line title
    c.setFillColor(WHITE)
    c.setFont('Helvetica-Bold', 42)
    c.drawString(40, H - 295, 'Theme')
    c.setFillColor(GOLD)
    c.drawString(152, H - 295, 'Comparison')

    c.setFillColor(WHITE)
    c.setFont('Helvetica-Bold', 42)
    c.drawString(40, H - 345, 'Brochure')

    # Subtitle
    c.setFillColor(HexColor('#A0B8D8'))
    c.setFont('Helvetica', 13)
    c.drawString(40, H - 378, 'A complete guide to all 6 StockEdge Smallcases')
    c.drawString(40, H - 396, 'for Retail Investors & Sales Teams')

    # Features strip
    c.setFillColor(SKY)
    c.rect(0, 195, W, 65, fill=1, stroke=0)
    features = [
        ('6', 'Investment\nCases'),
        ('18', 'Comparison\nParameters'),
        ('3', 'Investor\nPersonas'),
        ('100%', 'Data-Driven\nApproach'),
    ]
    fw = W / len(features)
    for i, (num, lbl) in enumerate(features):
        x = i * fw + fw / 2
        c.setFillColor(WHITE)
        c.setFont('Helvetica-Bold', 22)
        c.drawCentredString(x, 238, num)
        c.setFont('Helvetica', 8)
        for j, line in enumerate(lbl.split('\n')):
            c.drawCentredString(x, 222 - j * 11, line)

    # Bottom info bar
    c.setFillColor(HexColor('#091730'))
    c.rect(0, 0, W, 85, fill=1, stroke=0)
    c.setFillColor(GOLD)
    c.setFont('Helvetica-Bold', 9)
    c.drawString(30, 58, 'FOR EDUCATIONAL PURPOSES ONLY')
    c.setFillColor(HexColor('#7090B0'))
    c.setFont('Helvetica', 8)
    c.drawString(30, 44, 'Not investment advice. Past performance is not indicative of future returns.')
    c.drawString(30, 30, 'Investments in securities are subject to market risks. Read all related documents carefully.')
    c.setFillColor(WHITE)
    c.setFont('Helvetica', 8)
    c.drawRightString(W - 30, 44, 'stockedgeinvest.smallcase.com')
    c.drawRightString(W - 30, 30, 'May 2026  |  v1.0')


def make_page_header(canvas_obj, doc):
    c = canvas_obj
    # Thin navy top bar
    c.setFillColor(NAVY)
    c.rect(0, H - 36, W, 36, fill=1, stroke=0)
    c.setFillColor(GOLD)
    c.rect(0, H - 38, W, 2, fill=1, stroke=0)
    # Logo text
    c.setFillColor(WHITE)
    c.setFont('Helvetica-Bold', 11)
    c.drawString(30, H - 24, 'StockEdge')
    c.setFillColor(HexColor('#A0B8D8'))
    c.setFont('Helvetica', 9)
    c.drawRightString(W - 30, H - 24, 'Smallcase Theme Comparison Brochure  |  Confidential & Educational')
    # Footer
    c.setFillColor(LIGHT_BG)
    c.rect(0, 0, W, 26, fill=1, stroke=0)
    c.setStrokeColor(GOLD)
    c.setLineWidth(0.5)
    c.line(0, 26, W, 26)
    c.setFillColor(MID_GRAY)
    c.setFont('Helvetica', 7)
    c.drawString(30, 9, 'SEBI Reg: INH300007493  |  Not Investment Advice  |  Educational Use Only')
    c.drawRightString(W - 30, 9, f'Page {doc.page}')


# ── Styles ─────────────────────────────────────────────────────────────────────
styles = getSampleStyleSheet()

def style(name, **kw):
    return ParagraphStyle(name, **kw)

H1 = style('H1', fontSize=22, textColor=NAVY, fontName='Helvetica-Bold',
            spaceAfter=4, spaceBefore=16, leading=26)
H2 = style('H2', fontSize=15, textColor=WHITE, fontName='Helvetica-Bold',
            spaceAfter=2, spaceBefore=0, leading=18)
H3 = style('H3', fontSize=11, textColor=NAVY, fontName='Helvetica-Bold',
            spaceAfter=2, spaceBefore=8, leading=14)
BODY = style('BODY', fontSize=8.5, textColor=DARK_GRAY, fontName='Helvetica',
              leading=12, spaceAfter=2)
SMALL = style('SMALL', fontSize=7.5, textColor=MID_GRAY, fontName='Helvetica',
               leading=10, spaceAfter=1)
LABEL = style('LABEL', fontSize=7, textColor=MID_GRAY, fontName='Helvetica-Bold',
               leading=9, spaceAfter=0)
CELL = style('CELL', fontSize=7.5, textColor=DARK_GRAY, fontName='Helvetica',
              leading=10, spaceAfter=0)
CELL_BOLD = style('CELL_BOLD', fontSize=7.5, textColor=NAVY, fontName='Helvetica-Bold',
                   leading=10, spaceAfter=0)
DISCLAIMER = style('DISCLAIMER', fontSize=6.5, textColor=MID_GRAY, fontName='Helvetica',
                    leading=9, spaceAfter=0)
CENTER = style('CENTER', fontSize=9, textColor=DARK_GRAY, fontName='Helvetica',
                alignment=TA_CENTER, leading=11)
TITLE_CENTER = style('TITLE_CENTER', fontSize=18, textColor=NAVY, fontName='Helvetica-Bold',
                      alignment=TA_CENTER, leading=22, spaceAfter=4)

def pill(text, bg_color, text_color=WHITE):
    """Return a colored pill-badge paragraph."""
    hex_bg = bg_color.hexval() if hasattr(bg_color, 'hexval') else '#1F7AE0'
    hex_txt = '#FFFFFF'
    return Paragraph(
        f'<font color="{hex_txt}"><b>{text}</b></font>',
        ParagraphStyle('pill', fontSize=7, fontName='Helvetica-Bold',
                       backColor=bg_color, textColor=text_color,
                       leading=9, spaceAfter=0, borderPadding=2)
    )

def risk_pill(risk, color):
    icons = {'Low–Moderate': '●', 'Moderate': '●●', 'High': '●●●'}
    icon = icons.get(risk, '●')
    return Paragraph(
        f'<b>{icon} {risk}</b>',
        ParagraphStyle('risk', fontSize=7.5, fontName='Helvetica-Bold',
                       textColor=color, leading=9)
    )

def section_header(title, subtitle=''):
    return [
        HRFlowable(width='100%', thickness=0.5, color=LIGHT_GRAY, spaceAfter=6),
        Paragraph(title, H1),
        *([] if not subtitle else [Paragraph(subtitle, BODY)]),
        HRFlowable(width=60, thickness=3, color=GOLD, spaceAfter=10),
    ]


# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 2 — "Which Smallcase is best for whom?" summary
# ═══════════════════════════════════════════════════════════════════════════════
def build_summary_page():
    elems = []
    elems += section_header(
        'Which Smallcase is Best for Whom?',
        'A quick-reference guide to match investor profile with the right StockEdge Smallcase'
    )

    # 6-card grid table
    cards = []
    for c in CASES:
        card_data = [
            [Paragraph(f'<b>{c["name"]}</b>',
                       ParagraphStyle('cn', fontSize=8, fontName='Helvetica-Bold',
                                      textColor=WHITE, leading=10))],
            [Paragraph(f'<font color="#AADDFF">Category:</font> {c["category"]}',
                       ParagraphStyle('ccat', fontSize=7, textColor=WHITE,
                                      fontName='Helvetica', leading=9))],
            [Paragraph(f'<font color="#FFD580">Risk:</font> {c["risk"]}',
                       ParagraphStyle('crisk', fontSize=7, textColor=WHITE,
                                      fontName='Helvetica', leading=9))],
            [Paragraph(f'<font color="#A8F0B8">Horizon:</font> {c["horizon"]}',
                       ParagraphStyle('chor', fontSize=7, textColor=WHITE,
                                      fontName='Helvetica', leading=9))],
            [Paragraph(f'<font color="#FFD580">Min:</font> {c["sub_fee"]}',
                       ParagraphStyle('cfee', fontSize=7, textColor=WHITE,
                                      fontName='Helvetica', leading=9))],
            [Paragraph(c['persona'],
                       ParagraphStyle('cpers', fontSize=6.5, textColor=HexColor('#C0D8F0'),
                                      fontName='Helvetica', leading=9))],
        ]
        t = Table(card_data, colWidths=[73*mm])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), c['cat_color']),
            ('BACKGROUND', (0,1), (-1,-1), NAVY),
            ('TOPPADDING', (0,0), (-1,-1), 4),
            ('BOTTOMPADDING', (0,0), (-1,-1), 3),
            ('LEFTPADDING', (0,0), (-1,-1), 6),
            ('RIGHTPADDING', (0,0), (-1,-1), 4),
            ('BOX', (0,0), (-1,-1), 0.5, GOLD),
            ('LINEBELOW', (0,0), (-1,0), 1, GOLD),
        ]))
        cards.append(t)

    # 3-col grid
    rows = [cards[:3], cards[3:]]
    grid = Table([rows[0], rows[1]],
                 colWidths=[76*mm, 76*mm, 76*mm],
                 rowHeights=None)
    grid.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 3),
        ('RIGHTPADDING', (0,0), (-1,-1), 3),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    elems.append(grid)
    elems.append(Spacer(1, 10))

    # Quick-pick guide table
    elems.append(Paragraph('Quick Selection Guide by Investor Profile', H3))
    guide_data = [
        [Paragraph('<b>If you are...</b>', CELL_BOLD),
         Paragraph('<b>Choose</b>', CELL_BOLD),
         Paragraph('<b>Why</b>', CELL_BOLD)],
        ['New to direct equity investing', 'SE ETF Dynamic Wealth', 'Lowest risk, lowest entry (₹379), multi-asset safety'],
        ['Salaried, want stable compounding', 'SE Mother Stocks', '12 quality companies, low volatility, wealth protection'],
        ['Want large-cap momentum alpha', 'SE Momentum Nifty50 Top 10', 'Nifty universe, monthly systematic rotation'],
        ['Want to catch tomorrow\'s blue-chips', 'SE Momentum Nifty Next 50', 'Next50 stars identified early via momentum signals'],
        ['Want balanced large+mid momentum', 'SE Momentum Nifty200 Top 10', 'Broad Nifty200 — best risk/return balance'],
        ['HNI seeking maximum alpha', 'SE Momentum Nifty500 Top 10', 'Widest universe — all caps, highest growth potential'],
    ]
    def qrow(row):
        if isinstance(row[0], str):
            return [Paragraph(row[0], CELL), Paragraph(row[1], CELL_BOLD), Paragraph(row[2], CELL)]
        return row

    guide_table = Table(
        [guide_data[0]] + [qrow(r) for r in guide_data[1:]],
        colWidths=[65*mm, 70*mm, 95*mm]
    )
    guide_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY),
        ('TEXTCOLOR', (0,0), (-1,0), WHITE),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, LIGHT_BG]),
        ('GRID', (0,0), (-1,-1), 0.3, LIGHT_GRAY),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,0), 8),
        ('LINEBELOW', (0,0), (-1,0), 1.5, GOLD),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, LIGHT_BG]),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    elems.append(guide_table)
    return elems


# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 3 — Smallcases vs Mutual Funds
# ═══════════════════════════════════════════════════════════════════════════════
def build_mf_comparison_page():
    elems = []
    elems += section_header(
        'How Smallcases Differ from Mutual Funds',
        'Understanding the key structural, tax, and control differences'
    )

    compare_data = [
        [Paragraph('<b>Parameter</b>', CELL_BOLD),
         Paragraph('<b>Smallcase</b>', CELL_BOLD),
         Paragraph('<b>Mutual Fund</b>', CELL_BOLD)],
        ['Ownership', 'You directly own the stocks/ETFs in your Demat account', 'You own units of the fund — not the stocks directly'],
        ['Transparency', 'Full holdings visible before investing; real-time', 'Holdings disclosed monthly (with delay)'],
        ['Control', 'You decide when to buy/sell individual stocks', 'Fund manager decides — no investor control'],
        ['Minimum Investment', '₹379 (Dynamic Allocation) to ₹3,20,000+ (N500)', 'As low as ₹100 for most MFs'],
        ['Expense Ratio', 'Subscription fee (₹3,000–₹12,000/yr) + brokerage; no hidden charges', '0.5%–2% p.a. of AUM; charged daily'],
        ['Rebalancing', 'Notified via app; you execute rebalance (or SIP auto)', 'Fund manager rebalances internally; no action needed'],
        ['Taxation', 'Capital gains on each stock sale — granular tax control', 'Capital gains on unit redemption — simpler but less control'],
        ['LTCG Advantage', 'Stocks held >1 yr = LTCG at 10% (₹1L exemption)', 'Equity MF units held >1 yr = LTCG at 10%'],
        ['Customisation', 'Can exclude specific stocks if needed', 'No stock-level customisation possible'],
        ['Alpha Potential', 'Manager\'s momentum/quant strategy targets market-beating returns', 'Most active MFs underperform index after fees'],
        ['Broker Required', 'Yes — must have Demat account with partner broker', 'No Demat needed; invest via MFD or AMC directly'],
        ['Strategy Visibility', '100% rule-based; methodology disclosed upfront', 'Strategy described broadly; actual decisions opaque'],
    ]

    def fmt_row(row):
        if isinstance(row[0], str):
            return [
                Paragraph(row[0], CELL_BOLD),
                Paragraph(f'<font color="#1A6B2A">✓ {row[1]}</font>',
                          ParagraphStyle('sc', fontSize=7.5, textColor=HexColor('#1A6B2A'),
                                         fontName='Helvetica', leading=10)),
                Paragraph(row[2], CELL),
            ]
        return row

    t = Table(
        [compare_data[0]] + [fmt_row(r) for r in compare_data[1:]],
        colWidths=[45*mm, 82*mm, 103*mm]
    )
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY),
        ('TEXTCOLOR', (0,0), (-1,0), WHITE),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, LIGHT_BG]),
        ('GRID', (0,0), (-1,-1), 0.3, LIGHT_GRAY),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('FONTSIZE', (0,0), (-1,0), 8.5),
        ('LINEBELOW', (0,0), (-1,0), 1.5, GOLD),
        ('BACKGROUND', (1,1), (1,-1), HexColor('#F0FFF4')),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    elems.append(t)
    elems.append(Spacer(1, 8))

    # Key insight callout
    callout = Table([[
        Paragraph('💡 <b>Key Insight:</b> Smallcases give you stock-level ownership, strategy transparency, '
                  'and the potential for higher alpha — but require a Demat account and active rebalancing '
                  'participation. They are best suited for investors who want to be involved in '
                  'their portfolio construction.',
                  ParagraphStyle('callout', fontSize=8.5, textColor=NAVY,
                                 fontName='Helvetica', leading=12, leftIndent=0))
    ]], colWidths=[230*mm])
    callout.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), HexColor('#EEF4FF')),
        ('BOX', (0,0), (-1,-1), 1, SKY),
        ('LINEBEFORE', (0,0), (0,-1), 4, SKY),
        ('TOPPADDING', (0,0), (-1,-1), 10),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
    ]))
    elems.append(callout)
    return elems


# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 4 — Risk Selection Framework
# ═══════════════════════════════════════════════════════════════════════════════
def build_risk_selection_page():
    elems = []
    elems += section_header(
        'How to Select the Right Smallcase Based on Risk Appetite',
        'A structured decision framework for investors and advisors'
    )

    # Risk spectrum visual table
    spectrum_data = [
        [Paragraph('<b>Risk Appetite</b>', CELL_BOLD),
         Paragraph('<b>Investor Profile</b>', CELL_BOLD),
         Paragraph('<b>Recommended Smallcase(s)</b>', CELL_BOLD),
         Paragraph('<b>Suggested Allocation</b>', CELL_BOLD)],

        [Paragraph('<b>CONSERVATIVE</b>\n●', ParagraphStyle('rL', fontSize=8,
          fontName='Helvetica-Bold', textColor=GREEN_RISK, leading=10)),
         Paragraph('• Near-retirement or retired investor\n• First-time equity investor\n• Capital preservation priority\n• Sleep-well-at-night investor',
                   ParagraphStyle('ip', fontSize=7.5, fontName='Helvetica', leading=11, textColor=DARK_GRAY)),
         Paragraph('<b>SE ETF Dynamic Wealth Allocation</b>\nLow volatility + multi-asset protection',
                   ParagraphStyle('rs', fontSize=7.5, fontName='Helvetica', leading=11, textColor=GREEN_RISK)),
         Paragraph('70–80% Dynamic Allocation\n20–30% Mother Stocks',
                   CELL)],

        [Paragraph('<b>MODERATE</b>\n●●', ParagraphStyle('rM', fontSize=8,
          fontName='Helvetica-Bold', textColor=AMBER_RISK, leading=10)),
         Paragraph('• Salaried professional (30–45 yrs)\n• Wealth builder with 3–5 yr horizon\n• Some equity experience\n• Wants disciplined, systematic growth',
                   ParagraphStyle('ip2', fontSize=7.5, fontName='Helvetica', leading=11, textColor=DARK_GRAY)),
         Paragraph('<b>SE Mother Stocks</b> (primary)\n<b>SE Momentum Nifty50 Top 10</b> (growth)',
                   ParagraphStyle('rs2', fontSize=7.5, fontName='Helvetica', leading=11, textColor=AMBER_RISK)),
         Paragraph('50% Mother Stocks\n30% N50 Momentum\n20% Dynamic Allocation',
                   CELL)],

        [Paragraph('<b>AGGRESSIVE</b>\n●●●', ParagraphStyle('rH', fontSize=8,
          fontName='Helvetica-Bold', textColor=RED_RISK, leading=10)),
         Paragraph('• 25–40 yr investor with 5+ yr horizon\n• High income, moderate emergency fund\n• Experienced in equity markets\n• Seeking maximum alpha',
                   ParagraphStyle('ip3', fontSize=7.5, fontName='Helvetica', leading=11, textColor=DARK_GRAY)),
         Paragraph('<b>SE Momentum N500 Top 10</b> (core alpha)\n<b>SE Momentum Nifty Next 50</b> (satellite)',
                   ParagraphStyle('rs3', fontSize=7.5, fontName='Helvetica', leading=11, textColor=RED_RISK)),
         Paragraph('60% N500 Momentum\n25% Next50 Momentum\n15% Mother Stocks',
                   CELL)],

        [Paragraph('<b>BALANCED</b>\n●●', ParagraphStyle('rB', fontSize=8,
          fontName='Helvetica-Bold', textColor=SKY, leading=10)),
         Paragraph('• Diversification-seeking investor\n• Switching from MFs to direct equity\n• Wants large+mid exposure\n• Comfortable with monthly updates',
                   ParagraphStyle('ip4', fontSize=7.5, fontName='Helvetica', leading=11, textColor=DARK_GRAY)),
         Paragraph('<b>SE Momentum Nifty200 Top 10</b> (core)\n<b>SE Mother Stocks</b> (anchor)',
                   ParagraphStyle('rs4', fontSize=7.5, fontName='Helvetica', leading=11, textColor=SKY)),
         Paragraph('60% N200 Momentum\n30% Mother Stocks\n10% Dynamic Allocation',
                   CELL)],
    ]

    t = Table(spectrum_data, colWidths=[32*mm, 62*mm, 75*mm, 61*mm])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY),
        ('TEXTCOLOR', (0,0), (-1,0), WHITE),
        ('GRID', (0,0), (-1,-1), 0.3, LIGHT_GRAY),
        ('TOPPADDING', (0,0), (-1,-1), 7),
        ('BOTTOMPADDING', (0,0), (-1,-1), 7),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('FONTSIZE', (0,0), (-1,0), 8.5),
        ('LINEBELOW', (0,0), (-1,0), 1.5, GOLD),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BACKGROUND', (0,1), (0,1), HexColor('#F0FFF8')),
        ('BACKGROUND', (0,2), (0,2), HexColor('#FFFBF0')),
        ('BACKGROUND', (0,3), (0,3), HexColor('#FFF0F0')),
        ('BACKGROUND', (0,4), (0,4), HexColor('#F0F6FF')),
        ('ROWBACKGROUNDS', (1,1), (-1,-1), [None, None, None, None]),
    ]))
    elems.append(t)
    elems.append(Spacer(1, 10))

    # 5-step decision guide
    elems.append(Paragraph('5-Step Process to Select Your Smallcase', H3))

    steps = [
        ('STEP 1', 'Assess Your Risk Appetite', 'Rate yourself: How would you feel if your portfolio dropped 25%? Panic=Conservative, Concerned=Moderate, Opportunity=Aggressive'),
        ('STEP 2', 'Define Your Investment Horizon', 'Under 1 yr→Dynamic Allocation only. 1–3 yr→Nifty50 Momentum. 3–5+ yr→N500 or Mother Stocks'),
        ('STEP 3', 'Determine Your Investment Amount', 'Under ₹5,000→Dynamic Allocation (₹379 min). Under ₹1L→Mother Stocks or N50 Momentum. ₹1L+→Any smallcase'),
        ('STEP 4', 'Match Strategy Type', 'Want rules-based momentum alpha→Momentum series. Want quality stocks, low churn→Mother Stocks. Want multi-asset protection→Dynamic Allocation'),
        ('STEP 5', 'Consider Tax Position', 'High tax bracket investor→prefer longer hold (LTCG). Frequent trader mindset→momentum smallcases work well despite STCG'),
    ]

    step_rows = []
    for step, title, desc in steps:
        step_rows.append([
            Table([[Paragraph(f'<b>{step}</b>', ParagraphStyle('sn', fontSize=7, fontName='Helvetica-Bold',
                                                                 textColor=WHITE, leading=9, alignment=TA_CENTER))]],
                  colWidths=[18*mm]),
            Paragraph(f'<b>{title}</b><br/>{desc}',
                      ParagraphStyle('sd', fontSize=8, fontName='Helvetica',
                                     textColor=DARK_GRAY, leading=11))
        ])

    for i, row in enumerate(step_rows):
        row[0] = Table([[Paragraph(f'<b>STEP {i+1}</b>',
                                    ParagraphStyle('sn', fontSize=7, fontName='Helvetica-Bold',
                                                   textColor=WHITE, leading=9, alignment=TA_CENTER))]],
                        colWidths=[18*mm])
        row[0].setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), [SKY, TEAL, AMBER_RISK, PURPLE, GREEN_RISK][i]),
            ('TOPPADDING', (0,0), (-1,-1), 8),
            ('BOTTOMPADDING', (0,0), (-1,-1), 8),
            ('ALIGN', (0,0), (-1,-1), 'CENTER'),
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ]))

    steps_table = Table(step_rows, colWidths=[22*mm, 208*mm])
    steps_table.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.3, LIGHT_GRAY),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (0,-1), 0),
        ('LEFTPADDING', (1,0), (1,-1), 8),
        ('ROWBACKGROUNDS', (1,0), (1,-1), [WHITE, LIGHT_BG, WHITE, LIGHT_BG, WHITE]),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    elems.append(steps_table)
    return elems


# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 5–6 — Master Comparison Table (landscape-style, split across 2 pages)
# ═══════════════════════════════════════════════════════════════════════════════
def build_master_table_page1():
    elems = []
    elems += section_header(
        'Master Comparison Table — Part 1 of 2',
        'Strategy, Risk & Portfolio Characteristics'
    )

    # Column widths for 7 cols (name + 6 cases)
    cw = [38*mm] + [32.5*mm]*6

    def hdr(text):
        return Paragraph(f'<b>{text}</b>',
                         ParagraphStyle('th', fontSize=7, fontName='Helvetica-Bold',
                                        textColor=WHITE, leading=9, alignment=TA_CENTER))

    def case_hdr(c):
        return Paragraph(f'<b>{c["name"]}</b>',
                         ParagraphStyle('ch', fontSize=7, fontName='Helvetica-Bold',
                                        textColor=WHITE, leading=9, alignment=TA_CENTER))

    def param(text):
        return Paragraph(f'<b>{text}</b>',
                         ParagraphStyle('param', fontSize=7.5, fontName='Helvetica-Bold',
                                        textColor=NAVY, leading=10))

    def val(text, color=DARK_GRAY):
        return Paragraph(text, ParagraphStyle('val', fontSize=7.5, fontName='Helvetica',
                                               textColor=color, leading=10, alignment=TA_CENTER))

    rows = [
        # Header
        [hdr('Parameter')] + [case_hdr(c) for c in CASES],
        # Category
        [param('Category')] + [
            Paragraph(c['category'],
                      ParagraphStyle('cat', fontSize=7, fontName='Helvetica-Bold',
                                     textColor=c['cat_color'], leading=9, alignment=TA_CENTER))
            for c in CASES],
        # Objective (brief)
        [param('Objective')] + [val(c['objective'][:60]+'…' if len(c['objective'])>60 else c['objective']) for c in CASES],
        # Risk
        [param('Risk Level')] + [
            Paragraph(f'<b>{c["risk"]}</b>',
                      ParagraphStyle('r', fontSize=8, fontName='Helvetica-Bold',
                                     textColor=c['risk_color'], leading=9, alignment=TA_CENTER))
            for c in CASES],
        # Horizon
        [param('Ideal Horizon')] + [val(c['horizon']) for c in CASES],
        # Market Cap
        [param('Market Cap Exposure')] + [val(c['mktcap']) for c in CASES],
        # Sector Focus
        [param('Sector Focus')] + [val(c['sector']) for c in CASES],
        # Strategy Type
        [param('Strategy Type')] + [val(c['strategy'], SKY) for c in CASES],
        # Stocks
        [param('No. of Stocks')] + [val(str(c['stocks'])) for c in CASES],
        # Min Investment
        [param('Min Investment\n(Portfolio)')] + [val(c['min_invest']) for c in CASES],
        # Subscription Fee
        [param('Subscription Fee')] + [val(c['sub_fee'], GOLD) for c in CASES],
        # Volatility
        [param('Volatility Level')] + [
            Paragraph(f'<b>{c["volatility"]}</b>',
                      ParagraphStyle('v', fontSize=7.5, fontName='Helvetica-Bold',
                                     textColor=c['vol_color'], leading=9, alignment=TA_CENTER))
            for c in CASES],
        # Rebalancing
        [param('Rebalancing Freq.')] + [val(c['rebalance']) for c in CASES],
        # Market Condition
        [param('Ideal Market\nCondition')] + [val(c['mkt_condition']) for c in CASES],
        # Return potential
        [param('Return Potential\n(Indicative)')] + [val(c['return_potential'], GREEN_RISK) for c in CASES],
    ]

    t = Table(rows, colWidths=cw)
    ts = TableStyle([
        # Header row
        ('BACKGROUND', (0,0), (-1,0), NAVY),
        ('TEXTCOLOR', (0,0), (-1,0), WHITE),
        ('LINEBELOW', (0,0), (-1,0), 2, GOLD),
        # Category row
        ('BACKGROUND', (0,1), (0,-1), LIGHT_BG),
        # Alternating rows
        ('ROWBACKGROUNDS', (1,2), (-1,-1), [WHITE, LIGHT_BG]),
        # Grid
        ('GRID', (0,0), (-1,-1), 0.25, LIGHT_GRAY),
        ('LINEAFTER', (0,0), (0,-1), 1, LIGHT_GRAY),
        # Padding
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('ALIGN', (1,0), (-1,-1), 'CENTER'),
        # Case header coloring
        ('BACKGROUND', (1,0), (1,0), SKY),
        ('BACKGROUND', (2,0), (2,0), SKY),
        ('BACKGROUND', (3,0), (3,0), SKY),
        ('BACKGROUND', (4,0), (4,0), SKY),
        ('BACKGROUND', (5,0), (5,0), PURPLE),
        ('BACKGROUND', (6,0), (6,0), GREEN_RISK),
        # Risk row emphasis
        ('FONTNAME', (0,3), (-1,3), 'Helvetica-Bold'),
        # Highlight return row
        ('BACKGROUND', (0,14), (-1,14), HexColor('#F0FFF4')),
    ])
    t.setStyle(ts)
    elems.append(t)
    return elems


def build_master_table_page2():
    elems = []
    elems += section_header(
        'Master Comparison Table — Part 2 of 2',
        'Tax, Investor Fit & Strategic Differentiators'
    )

    cw = [38*mm] + [32.5*mm]*6

    def hdr(text):
        return Paragraph(f'<b>{text}</b>',
                         ParagraphStyle('th', fontSize=7, fontName='Helvetica-Bold',
                                        textColor=WHITE, leading=9, alignment=TA_CENTER))
    def case_hdr(c):
        return Paragraph(f'<b>{c["name"]}</b>',
                         ParagraphStyle('ch', fontSize=7, fontName='Helvetica-Bold',
                                        textColor=WHITE, leading=9, alignment=TA_CENTER))
    def param(text):
        return Paragraph(f'<b>{text}</b>',
                         ParagraphStyle('param', fontSize=7.5, fontName='Helvetica-Bold',
                                        textColor=NAVY, leading=10))
    def val(text, color=DARK_GRAY):
        return Paragraph(text, ParagraphStyle('val', fontSize=7.5, fontName='Helvetica',
                                               textColor=color, leading=10, alignment=TA_CENTER))

    rows = [
        [hdr('Parameter')] + [case_hdr(c) for c in CASES],
        [param('Drawdown\nCharacteristics')] + [val(c['drawdown'][:55]+'…' if len(c['drawdown'])>55 else c['drawdown']) for c in CASES],
        [param('SIP or Lump Sum?')] + [val(c['sip_lump']) for c in CASES],
        [param('Tax Efficiency')] + [val(c['tax'][:55]+'…' if len(c['tax'])>55 else c['tax']) for c in CASES],
        [param('Key Differentiator')] + [val(c['differentiator'][:60]+'…' if len(c['differentiator'])>60 else c['differentiator'], SKY) for c in CASES],
        [param('Investor Persona')] + [val(c['persona'][:65]+'…' if len(c['persona'])>65 else c['persona']) for c in CASES],
        [param('Similar Alternative')] + [val(c['alternatives']) for c in CASES],
        [param('Ideal For')] + [val(c['investor_type']) for c in CASES],
    ]

    t = Table(rows, colWidths=cw)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY),
        ('TEXTCOLOR', (0,0), (-1,0), WHITE),
        ('LINEBELOW', (0,0), (-1,0), 2, GOLD),
        ('BACKGROUND', (0,1), (0,-1), LIGHT_BG),
        ('ROWBACKGROUNDS', (1,1), (-1,-1), [WHITE, LIGHT_BG]),
        ('GRID', (0,0), (-1,-1), 0.25, LIGHT_GRAY),
        ('LINEAFTER', (0,0), (0,-1), 1, LIGHT_GRAY),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('ALIGN', (1,0), (-1,-1), 'CENTER'),
        ('BACKGROUND', (1,0), (1,0), SKY),
        ('BACKGROUND', (2,0), (2,0), SKY),
        ('BACKGROUND', (3,0), (3,0), SKY),
        ('BACKGROUND', (4,0), (4,0), SKY),
        ('BACKGROUND', (5,0), (5,0), PURPLE),
        ('BACKGROUND', (6,0), (6,0), GREEN_RISK),
        ('BACKGROUND', (0,4), (-1,4), HexColor('#EEF4FF')),
    ]))
    elems.append(t)
    elems.append(Spacer(1, 10))

    # Sales pitch callout box
    elems.append(Paragraph('Sales Advisor Quick-Reference: Key Differentiators', H3))

    pitch_data = [
        [Paragraph('<b>Smallcase</b>', CELL_BOLD),
         Paragraph('<b>One-Line Sales Pitch</b>', CELL_BOLD),
         Paragraph('<b>Close With...</b>', CELL_BOLD)],
        ['SE Mother Stocks', '"Own India\'s 12 most powerful conglomerates — research-curated, monthly reviewed"',
         '"Perfect if you want quality over quantity"'],
        ['SE Momentum N50', '"Science, not gut. Systematically stay in top 10 Nifty winners every month"',
         '"The rules never change — only the winners do"'],
        ['SE Momentum Next50', '"Tomorrow\'s Nifty50 stocks — identified today using data"',
         '"You invested in Reliance before it became Reliance"'],
        ['SE Momentum N200', '"Best of large AND large-mid — a portfolio that thrives in all markets"',
         '"Broader opportunity, same discipline"'],
        ['SE Momentum N500', '"Widest alpha universe in the market — every momentum winner, all caps"',
         '"Maximum alpha, systematic execution — the HNI choice"'],
        ['SE ETF Dynamic Wealth', '"Multi-asset protection — equities, gold, and liquidity in one smart portfolio"',
         '"Start for under ₹500. Perfect if you\'re new or nervous"'],
    ]

    def fmt_pitch(row):
        if isinstance(row[0], str):
            return [Paragraph(f'<b>{row[0]}</b>', CELL_BOLD),
                    Paragraph(f'<i>{row[1]}</i>',
                              ParagraphStyle('pi', fontSize=7.5, fontName='Helvetica-Oblique',
                                             textColor=DARK_GRAY, leading=10)),
                    Paragraph(row[2],
                              ParagraphStyle('pc', fontSize=7.5, fontName='Helvetica',
                                             textColor=TEAL, leading=10))]
        return row

    pt = Table(
        [pitch_data[0]] + [fmt_pitch(r) for r in pitch_data[1:]],
        colWidths=[52*mm, 100*mm, 78*mm]
    )
    pt.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY),
        ('TEXTCOLOR', (0,0), (-1,0), WHITE),
        ('LINEBELOW', (0,0), (-1,0), 1.5, GOLD),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, LIGHT_BG]),
        ('GRID', (0,0), (-1,-1), 0.3, LIGHT_GRAY),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('FONTSIZE', (0,0), (-1,0), 8),
    ]))
    elems.append(pt)
    return elems


# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 7 — Customer-Friendly Simplified View
# ═══════════════════════════════════════════════════════════════════════════════
def build_simple_page():
    elems = []
    elems += section_header(
        'Simplified Customer View',
        'Everything you need to know before investing — without the jargon'
    )

    for i, c in enumerate(CASES):
        # Card-style layout per case
        card_rows = [
            [
                Paragraph(f'<b>{c["name"]}</b>',
                          ParagraphStyle('cn', fontSize=11, fontName='Helvetica-Bold',
                                         textColor=WHITE, leading=13)),
                Paragraph(f'<b>{c["category"]}</b>',
                          ParagraphStyle('cc', fontSize=8, fontName='Helvetica-Bold',
                                         textColor=WHITE, leading=10, alignment=TA_RIGHT)),
            ],
        ]
        header_table = Table(card_rows, colWidths=[150*mm, 80*mm])
        header_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), c['cat_color']),
            ('TOPPADDING', (0,0), (-1,-1), 7),
            ('BOTTOMPADDING', (0,0), (-1,-1), 7),
            ('LEFTPADDING', (0,0), (-1,-1), 10),
            ('RIGHTPADDING', (0,0), (-1,-1), 10),
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ]))

        # Info grid
        info = [
            [Paragraph('<b>What it does:</b>', CELL_BOLD),
             Paragraph(c['objective'], CELL),
             Paragraph('<b>Best for:</b>', CELL_BOLD),
             Paragraph(c['investor_type'], CELL)],
            [Paragraph('<b>Risk:</b>', CELL_BOLD),
             Paragraph(f'<b>{c["risk"]}</b>',
                       ParagraphStyle('r2', fontSize=8, fontName='Helvetica-Bold',
                                      textColor=c['risk_color'], leading=10)),
             Paragraph('<b>Horizon:</b>', CELL_BOLD),
             Paragraph(c['horizon'], CELL)],
            [Paragraph('<b>Returns (indicative):</b>', CELL_BOLD),
             Paragraph(c['return_potential'], ParagraphStyle('ret', fontSize=8,
               fontName='Helvetica-Bold', textColor=GREEN_RISK, leading=10)),
             Paragraph('<b>Subscription:</b>', CELL_BOLD),
             Paragraph(c['sub_fee'], CELL)],
            [Paragraph('<b>Strategy:</b>', CELL_BOLD),
             Paragraph(c['strategy'], CELL),
             Paragraph('<b>SIP or Lump Sum:</b>', CELL_BOLD),
             Paragraph(c['sip_lump'], CELL)],
            [Paragraph('<b>Key Edge:</b>', CELL_BOLD),
             Paragraph(c['differentiator'], CELL),
             Paragraph('<b>Market Condition:</b>', CELL_BOLD),
             Paragraph(c['mkt_condition'], CELL)],
        ]

        info_table = Table(info, colWidths=[35*mm, 80*mm, 35*mm, 80*mm])
        info_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (0,-1), LIGHT_BG),
            ('BACKGROUND', (2,0), (2,-1), LIGHT_BG),
            ('GRID', (0,0), (-1,-1), 0.3, LIGHT_GRAY),
            ('TOPPADDING', (0,0), (-1,-1), 5),
            ('BOTTOMPADDING', (0,0), (-1,-1), 5),
            ('LEFTPADDING', (0,0), (-1,-1), 6),
            ('RIGHTPADDING', (0,0), (-1,-1), 6),
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
            ('FONTSIZE', (0,0), (-1,-1), 7.5),
        ]))

        elems.append(KeepTogether([header_table, info_table, Spacer(1, 8)]))

    return elems


# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 8 — Disclaimer + Design Suggestions
# ═══════════════════════════════════════════════════════════════════════════════
def build_last_page():
    elems = []
    elems += section_header(
        'PPT & Canva Design Recommendations',
        'Guidelines for converting this brochure into presentation formats'
    )

    design_data = [
        [Paragraph('<b>Format</b>', CELL_BOLD),
         Paragraph('<b>Recommended Layout</b>', CELL_BOLD),
         Paragraph('<b>Key Visuals to Include</b>', CELL_BOLD)],
        ['PowerPoint / Google Slides',
         '16:9 widescreen. Navy + Gold theme. 1 smallcase per slide with icon, 4 KPIs in pill badges',
         'Risk meter graphic, horizon timeline bar, mini comparison radar chart'],
        ['Canva Brochure',
         'A4 or A5. Use StockEdge\'s brand navy (#0B1F4A) + gold (#D4A017). 6-panel grid layout',
         'Donut chart for market cap exposure; color-coded risk pills; investor persona icons'],
        ['Website Comparison Page',
         'Sticky column headers, mobile-responsive cards, filter by risk/horizon/category',
         'Interactive radar chart (Chart.js), animated risk meter, comparison checkbox feature'],
        ['Mobile PDF',
         'Portrait A4, font size 9+, simplified 2-col layout, one smallcase per screen',
         'Large pill badges, icon-first design, swipeable card format'],
    ]

    def fmt_design(row):
        if isinstance(row[0], str):
            return [Paragraph(f'<b>{row[0]}</b>', CELL_BOLD),
                    Paragraph(row[1], CELL),
                    Paragraph(row[2], CELL)]
        return row

    dt = Table(
        [design_data[0]] + [fmt_design(r) for r in design_data[1:]],
        colWidths=[50*mm, 90*mm, 90*mm]
    )
    dt.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY),
        ('TEXTCOLOR', (0,0), (-1,0), WHITE),
        ('LINEBELOW', (0,0), (-1,0), 1.5, GOLD),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, LIGHT_BG]),
        ('GRID', (0,0), (-1,-1), 0.3, LIGHT_GRAY),
        ('TOPPADDING', (0,0), (-1,-1), 7),
        ('BOTTOMPADDING', (0,0), (-1,-1), 7),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('FONTSIZE', (0,0), (-1,0), 8),
    ]))
    elems.append(dt)
    elems.append(Spacer(1, 10))

    # Recommended charts
    elems.append(Paragraph('Recommended Charts & Graphs for Visual Brochure', H3))
    charts_data = [
        [Paragraph('<b>Chart Type</b>', CELL_BOLD),
         Paragraph('<b>What to Show</b>', CELL_BOLD),
         Paragraph('<b>Best For</b>', CELL_BOLD)],
        ['Radar / Spider Chart', 'Compare all 6 smallcases across 6 axes: Risk, Return, Volatility, Min. Invest, Horizon, Tax Efficiency', 'At-a-glance visual comparison'],
        ['Horizontal Bar Chart', 'Expected Return Range (CAGR) for each smallcase — sorted low to high', 'Return potential comparison'],
        ['Risk-Return Scatter Plot', 'X-axis: Risk level (1–5), Y-axis: Return potential; bubble size = min. investment', 'Strategic positioning map'],
        ['Market Cap Donut Chart', 'Per-smallcase: % Large / Mid / Small / Multi-asset allocation', 'Portfolio composition clarity'],
        ['Timeline Comparison Bar', 'Color-coded investment horizon for each smallcase side by side', 'Investor horizon matching'],
        ['Heat Map Table', 'Color-coded 6×6 grid: each smallcase vs each parameter (green=good, red=caution)', 'Sales team quick scan'],
    ]

    def fmt_chart(row):
        if isinstance(row[0], str):
            return [Paragraph(f'<b>{row[0]}</b>', CELL_BOLD), Paragraph(row[1], CELL), Paragraph(row[2], CELL)]
        return row

    ct = Table(
        [charts_data[0]] + [fmt_chart(r) for r in charts_data[1:]],
        colWidths=[55*mm, 110*mm, 65*mm]
    )
    ct.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY),
        ('TEXTCOLOR', (0,0), (-1,0), WHITE),
        ('LINEBELOW', (0,0), (-1,0), 1.5, GOLD),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, LIGHT_BG]),
        ('GRID', (0,0), (-1,-1), 0.3, LIGHT_GRAY),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('FONTSIZE', (0,0), (-1,0), 8),
    ]))
    elems.append(ct)
    elems.append(Spacer(1, 14))

    # Legal disclaimer
    disc_box = Table([[
        Paragraph(
            '<b>IMPORTANT DISCLAIMER</b><br/>'
            'This brochure is produced by Stockedge Fintech Private Limited (SEBI Registered Research Analyst: INH300007493) '
            'for educational and informational purposes only. It does not constitute investment advice, a recommendation, '
            'or an offer to buy or sell any securities. Returns mentioned are indicative and based on backtested '
            'or historical data; past performance is not indicative of future results. Investments in securities markets '
            'are subject to market risks. Subscription fees mentioned are approximate and subject to change. '
            'Please read all offer-related documents carefully before investing. Consult a SEBI-registered financial '
            'advisor for personalised investment guidance. StockEdge is not liable for any investment decisions '
            'made based on this document.',
            DISCLAIMER)
    ]], colWidths=[230*mm])
    disc_box.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), LIGHT_BG),
        ('BOX', (0,0), (-1,-1), 0.5, MID_GRAY),
        ('TOPPADDING', (0,0), (-1,-1), 10),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
        ('RIGHTPADDING', (0,0), (-1,-1), 12),
    ]))
    elems.append(disc_box)
    return elems


# ═══════════════════════════════════════════════════════════════════════════════
# BUILD DOCUMENT
# ═══════════════════════════════════════════════════════════════════════════════
OUTPUT = '/mnt/user-data/outputs/StockEdge_Smallcase_Comparison_Brochure.pdf'

doc = SimpleDocTemplate(
    OUTPUT,
    pagesize=A4,
    leftMargin=20*mm,
    rightMargin=20*mm,
    topMargin=45,
    bottomMargin=35,
    title='StockEdge Smallcase Theme Comparison Brochure',
    author='Stockedge Fintech Private Limited',
    subject='Investment Education — Smallcase Comparison',
)

story = []

# Cover — no header/footer
story.append(Spacer(1, 0))  # placeholder, cover drawn in onFirstPage

# Page 2: Summary
story.append(PageBreak())
story += build_summary_page()

# Page 3: Smallcases vs MFs
story.append(PageBreak())
story += build_mf_comparison_page()

# Page 4: Risk Selection
story.append(PageBreak())
story += build_risk_selection_page()

# Page 5: Master Table Part 1
story.append(PageBreak())
story += build_master_table_page1()

# Page 6: Master Table Part 2
story.append(PageBreak())
story += build_master_table_page2()

# Page 7: Customer Simplified
story.append(PageBreak())
story += build_simple_page()

# Page 8: Design guide + disclaimer
story.append(PageBreak())
story += build_last_page()


def on_first_page(canvas_obj, doc):
    make_cover_page(canvas_obj, doc)


def on_later_pages(canvas_obj, doc):
    make_page_header(canvas_obj, doc)


doc.build(story, onFirstPage=on_first_page, onLaterPages=on_later_pages)
print("PDF generated successfully:", OUTPUT)
