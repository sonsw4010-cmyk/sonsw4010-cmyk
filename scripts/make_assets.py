"""Generate vibrant, animated light/dark SVG cards for Sangwoo Son's GitHub Profile README."""

from __future__ import annotations

import hashlib
import re
import shutil
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS_ROOT = ROOT / "assets"
README_PATH = ROOT / "README.md"

FONT = "-apple-system, BlinkMacSystemFont, 'Pretendard Variable', Pretendard, 'Segoe UI', 'Noto Sans KR', 'Malgun Gothic', sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

THEMES = {
    "light": {
        "card": "#f6f8fa",
        "tile": "#ffffff",
        "border": "#e2e8f0",
        "text": "#0f172a",
        "sub": "#334155",
        "muted": "#64748b",
        "track": "#e2e8f0",
        "shadow": "0.08",
        "blob_op": "0.24",
        "blue": "#2563eb",
        "blue_soft": "#dbeafe",
        "indigo": "#4f46e5",
        "emerald": "#059669",
        "emerald_soft": "#d1fae5",
        "teal": "#0d9488",
        "violet": "#7c3aed",
        "violet_soft": "#ede9fe",
        "pink": "#db2777",
        "pink_soft": "#fce7f3",
        "amber": "#d97706",
        "amber_soft": "#fef3c7",
        "btn_primary_bg": "#2563eb",
        "btn_primary_fg": "#ffffff",
        "btn_sec_bg": "#ffffff",
        "btn_sec_fg": "#0f172a",
        "btn_sec_border": "#cbd5e1",
    },
    "dark": {
        "card": "#161b22",
        "tile": "#1f2631",
        "border": "#30363d",
        "text": "#f0f6fc",
        "sub": "#c9d1d9",
        "muted": "#8b949e",
        "track": "#30363d",
        "shadow": "0.42",
        "blob_op": "0.28",
        "blue": "#60a5fa",
        "blue_soft": "#172554",
        "indigo": "#818cf8",
        "emerald": "#34d399",
        "emerald_soft": "#064e3b",
        "teal": "#2dd4bf",
        "violet": "#a78bfa",
        "violet_soft": "#2e1065",
        "pink": "#f472b6",
        "pink_soft": "#500724",
        "amber": "#fbbf24",
        "amber_soft": "#451a03",
        "btn_primary_bg": "#3b82f6",
        "btn_primary_fg": "#ffffff",
        "btn_sec_bg": "#1f2631",
        "btn_sec_fg": "#f0f6fc",
        "btn_sec_border": "#3b434f",
    },
}

STYLE = """<style>
.up{animation:up .8s cubic-bezier(.2,.7,.2,1) both}
.d1{animation-delay:.07s}.d2{animation-delay:.14s}.d3{animation-delay:.22s}
@keyframes up{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:translateY(0)}}
.pulse{transform-box:fill-box;transform-origin:center;animation:pulse 2.2s ease-out infinite}
@keyframes pulse{from{transform:scale(1);opacity:.75}to{transform:scale(2.6);opacity:0}}
.drift{animation:drift 11s ease-in-out infinite alternate}
.drift2{animation:drift2 14s ease-in-out infinite alternate}
@keyframes drift{to{transform:translate(56px,20px)}}
@keyframes drift2{to{transform:translate(-64px,-18px)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>"""


def text_width(s: str, size: float, bold: bool = False) -> float:
    w = 0.0
    for ch in s:
        if 0xAC00 <= ord(ch) <= 0xD7A3:
            w += 0.94
        elif ord(ch) > 0x2E80:
            w += 1.0
        elif ch in " il.,:;'|·-/()":
            w += 0.32
        elif ch.isupper() or ch.isdigit() or ch in "mw@%":
            w += 0.64
        else:
            w += 0.54
    return w * size * (1.06 if bold else 1.0)


def mono_width(s: str, size: float, bold: bool = False) -> float:
    w = 0.0
    for ch in s:
        if 0xAC00 <= ord(ch) <= 0xD7A3 or ord(ch) > 0x2E80:
            w += 0.98
        else:
            w += 0.62
    return w * size * (1.05 if bold else 1.0)


def wrap_svg(w: int, h: int, label: str, body: str, defs: str = "") -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{escape(label)}">\n'
        f'<defs>{STYLE}{defs}</defs>\n'
        f'<g font-family="{FONT}">\n{body}\n</g>\n'
        f'</svg>\n'
    )


def render_chips(
    items: list[tuple[str, str]],
    x: float,
    y: float,
    max_x: float,
    t: dict[str, str],
    size: int = 11.5,
    h: int = 25,
    gap: int = 7,
) -> str:
    out = []
    x0 = x
    for label, dot_color in items:
        w = max(56.0, mono_width(label, size) + 30)
        if x + w > max_x and x > x0:
            x = x0
            y += h + 7
        out.append(
            f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h}" rx="{h // 2}" '
            f'fill="{t["tile"]}" stroke="{t["border"]}"/>'
        )
        out.append(f'<circle cx="{x + 12:.1f}" cy="{y + h / 2:.1f}" r="3.6" fill="{dot_color}"/>')
        out.append(
            f'<text x="{x + 21:.1f}" y="{y + h / 2 + size * 0.35:.1f}" font-family="{MONO}" '
            f'font-size="{size}" font-weight="500" fill="{t["sub"]}">{escape(label)}</text>'
        )
        x += w + gap
    return "\n".join(out)


def render_header(theme: str) -> str:
    t = THEMES[theme]
    defs = f'''
<clipPath id="hc"><rect width="880" height="264" rx="22"/></clipPath>
<filter id="blur" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="46"/></filter>
<filter id="sh" x="-12%" y="-12%" width="124%" height="132%">
  <feDropShadow dx="0" dy="8" stdDeviation="12" flood-color="#000000" flood-opacity="{t['shadow']}"/>
</filter>
<linearGradient id="g-accent" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="440" y2="0" spreadMethod="reflect">
  <stop offset="0%" stop-color="{t['blue']}"/>
  <stop offset="50%" stop-color="{t['violet']}"/>
  <stop offset="100%" stop-color="{t['emerald']}"/>
  <animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="880 0" dur="10s" repeatCount="indefinite"/>
</linearGradient>'''

    skill_chips = render_chips(
        [
            ("Vision AI", t["blue"]),
            ("Async Model Serving", t["emerald"]),
            ("Synthetic Data QA", t["violet"]),
            ("Docker", t["amber"]),
        ],
        x=40,
        y=198,
        max_x=544,
        t=t,
        size=11,
        h=26,
        gap=6,
    )

    body = f'''<g clip-path="url(#hc)">
  <rect width="880" height="264" rx="22" fill="{t['card']}"/>
  <g filter="url(#blur)" opacity="{t['blob_op']}">
    <circle class="drift" cx="120" cy="40" r="130" fill="{t['blue']}"/>
    <circle class="drift2" cx="460" cy="240" r="140" fill="{t['violet']}"/>
    <circle class="drift" cx="810" cy="70" r="120" fill="{t['emerald']}"/>
  </g>
  <rect x="0.5" y="0.5" width="879" height="263" rx="22" fill="none" stroke="{t['border']}"/>
  <rect x="0" y="0" width="880" height="3.5" fill="url(#g-accent)"/>

  <!-- Left intro -->
  <g class="up">
    <rect x="40" y="34" width="234" height="26" rx="13" fill="{t['tile']}" stroke="{t['border']}"/>
    <circle cx="55" cy="47" r="4" fill="url(#g-accent)"/>
    <text x="66" y="51" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{t['blue']}">AI · VISION · MODEL SERVING</text>
  </g>

  <g class="up d1">
    <text x="40" y="108" font-size="38" font-weight="800" letter-spacing="-0.8" fill="{t['text']}">손상우</text>
    <text x="164" y="108" font-size="23" font-weight="500" fill="{t['muted']}">Sangwoo Son</text>
  </g>

  <g class="up d2">
    <text x="40" y="146" font-size="16" font-weight="600" fill="{t['sub']}">Vision AI 모델 학습부터 FastAPI · Django · Docker</text>
    <text x="40" y="170" font-size="16" font-weight="600" fill="{t['sub']}">비동기 서빙까지 End-to-End로 연결합니다.</text>
  </g>

  <g class="up d3">{skill_chips}</g>

  <!-- Right LIVE Serving Pipeline Widget -->
  <g transform="translate(556 26)"><g class="up d2">
    <rect width="292" height="212" rx="18" fill="{t['tile']}" stroke="{t['border']}" filter="url(#sh)"/>
    <circle class="pulse" cx="24" cy="24" r="4.5" fill="{t['emerald']}"/>
    <circle cx="24" cy="24" r="4.5" fill="{t['emerald']}"/>
    <text x="36" y="28.5" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{t['text']}">LIVE PIPELINE</text>
    <text x="274" y="28.5" text-anchor="end" font-family="{MONO}" font-size="11" fill="{t['muted']}">Docker · 5 svcs</text>

    <!-- Mini pipeline flow -->
    <g transform="translate(16 44)">
      <rect width="260" height="58" rx="12" fill="{t['card']}" stroke="{t['border']}"/>
      <rect x="10" y="14" width="70" height="30" rx="8" fill="{t['blue_soft']}"/>
      <text x="45" y="33" text-anchor="middle" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{t['blue']}">YOLO11</text>

      <line x1="82" y1="29" x2="96" y2="29" stroke="{t['muted']}" stroke-width="1.5" stroke-dasharray="3 2"/>
      <circle cy="29" r="3" fill="{t['blue']}">
        <animate attributeName="cx" values="82;96;82" dur="1.8s" repeatCount="indefinite"/>
      </circle>

      <rect x="98" y="14" width="66" height="30" rx="8" fill="{t['emerald_soft']}"/>
      <text x="131" y="33" text-anchor="middle" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{t['emerald']}">FastAPI</text>

      <line x1="166" y1="29" x2="180" y2="29" stroke="{t['muted']}" stroke-width="1.5" stroke-dasharray="3 2"/>
      <circle cy="29" r="3" fill="{t['emerald']}">
        <animate attributeName="cx" values="166;180;166" dur="1.8s" begin="0.4s" repeatCount="indefinite"/>
      </circle>

      <rect x="182" y="14" width="68" height="30" rx="8" fill="{t['violet_soft']}"/>
      <text x="216" y="33" text-anchor="middle" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{t['violet']}">Celery</text>
    </g>

    <!-- Live Metrics -->
    <g transform="translate(18 118)">
      <text x="0" y="12" font-size="11.5" font-weight="600" fill="{t['muted']}">Unseen LOSO Accuracy</text>
      <text x="256" y="12" text-anchor="end" font-family="{MONO}" font-size="12" font-weight="700" fill="{t['blue']}">85.1%</text>
      <rect x="0" y="20" width="256" height="7" rx="3.5" fill="{t['track']}"/>
      <rect x="0" y="20" width="218" height="7" rx="3.5" fill="{t['blue']}"/>

      <text x="0" y="48" font-size="11.5" font-weight="600" fill="{t['muted']}">Async HTTP Latency</text>
      <text x="256" y="48" text-anchor="end" font-family="{MONO}" font-size="12" font-weight="700" fill="{t['emerald']}">40 ms (-80.95%)</text>
      <rect x="0" y="56" width="256" height="7" rx="3.5" fill="{t['track']}"/>
      <rect x="0" y="56" width="207" height="7" rx="3.5" fill="{t['emerald']}"/>

      <text x="0" y="81" font-family="{MONO}" font-size="10.5" fill="{t['muted']}">RTX 22.15 ms · Thesis 99.03% (CV 87–91%)</text>
    </g>
  </g></g>
</g>'''
    return wrap_svg(880, 264, "손상우 Sangwoo Son Header", body, defs)


def render_button(label: str, theme: str, primary: bool = False, dot_color: str | None = None) -> str:
    t = THEMES[theme]
    lead = 14 if dot_color else 0
    w = max(106, int(text_width(label, 13, bold=True) + 36 + lead))
    bg = t["btn_primary_bg"] if primary else t["btn_sec_bg"]
    fg = t["btn_primary_fg"] if primary else t["btn_sec_fg"]
    border = t["btn_primary_bg"] if primary else t["btn_sec_border"]
    dot_svg = f'<circle cx="18" cy="18" r="4" fill="{dot_color}"/>' if dot_color else ""
    tx = (w + lead) / 2
    body = (
        f'<rect x="0.5" y="0.5" width="{w - 1}" height="35" rx="17.5" fill="{bg}" stroke="{border}"/>\n'
        f'{dot_svg}\n'
        f'<text x="{tx:.1f}" y="22.5" text-anchor="middle" font-size="13" font-weight="600" fill="{fg}">{escape(label)}</text>'
    )
    return wrap_svg(w, 36, label, body)


def render_project_card(
    num: str,
    title: str,
    badge: str,
    desc1: str,
    desc2: str,
    tags: list[str],
    accent_key: str,
    soft_key: str,
    right_panel: str,
    theme: str,
) -> str:
    t = THEMES[theme]
    accent = t[accent_key]
    soft = t[soft_key]
    cid = f"pc-{num}"
    defs = f'''
<clipPath id="{cid}"><rect width="880" height="214" rx="20"/></clipPath>
<filter id="pb-{num}" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="38"/></filter>'''

    badge_w = max(112.0, text_width(badge, 11.5, bold=True) + 22)
    tag_svg = render_chips([(tag, accent) for tag in tags], x=34, y=132, max_x=578, t=t, size=11, h=24, gap=6)

    body = f'''<g clip-path="url(#{cid})">
  <rect width="880" height="214" rx="20" fill="{t['card']}"/>
  <circle cx="820" cy="40" r="120" fill="{accent}" opacity="{t['blob_op']}" filter="url(#pb-{num})"/>
  <rect x="0" y="0" width="6" height="214" fill="{accent}"/>
  <rect x="0.5" y="0.5" width="879" height="213" rx="20" fill="none" stroke="{t['border']}"/>

  <!-- Left content -->
  <text x="34" y="42" font-family="{MONO}" font-size="13" font-weight="700" fill="{accent}">{escape(num)}</text>
  <rect x="62" y="25" width="{badge_w:.0f}" height="24" rx="12" fill="{soft}"/>
  <text x="{62 + badge_w / 2:.1f}" y="41" text-anchor="middle" font-size="11.5" font-weight="700" fill="{accent}">{escape(badge)}</text>

  <text x="34" y="76" font-size="21" font-weight="800" letter-spacing="-0.4" fill="{t['text']}">{escape(title)}</text>
  <text x="34" y="102" font-size="13.8" fill="{t['sub']}">{escape(desc1)}</text>
  <text x="34" y="122" font-size="13.8" fill="{t['sub']}">{escape(desc2)}</text>

  {tag_svg}

  <!-- Right visual KPI panel -->
  <g transform="translate(604 20)">
    <rect width="256" height="174" rx="15" fill="{t['tile']}" stroke="{t['border']}"/>
    {right_panel}
  </g>
</g>'''
    return wrap_svg(880, 214, f"{num} {title}", body, defs)


def render_small_card(
    title: str,
    badge: str,
    line1: str,
    bars: list[tuple[str, str, float, bool]],
    foot: str,
    accent_key: str,
    soft_key: str,
    theme: str,
) -> str:
    t = THEMES[theme]
    accent = t[accent_key]
    soft = t[soft_key]
    cid = f"sc-{accent_key}"
    defs = f'<clipPath id="{cid}"><rect width="430" height="206" rx="18"/></clipPath>'
    bw = min(386.0, max(120.0, text_width(badge, 11, bold=True) + 22))

    bar_rows = []
    for idx, (label, val_str, pct, is_key) in enumerate(bars):
        ry = 112 + idx * 22
        bar_w = max(8.0, min(142.0, 142.0 * pct))
        fill = accent if is_key else t["muted"]
        op = "1" if is_key else "0.48"
        val_fill = accent if is_key else t["sub"]
        lbl_weight = "700" if is_key else "500"
        bar_rows.append(
            f'  <text x="22" y="{ry}" font-size="11.5" font-weight="{lbl_weight}" fill="{t["sub"]}">{escape(label)}</text>\n'
            f'  <rect x="196" y="{ry - 9}" width="142" height="9" rx="4.5" fill="{t["track"]}"/>\n'
            f'  <rect x="196" y="{ry - 9}" width="{bar_w:.1f}" height="9" rx="4.5" fill="{fill}" opacity="{op}"/>\n'
            f'  <text x="408" y="{ry}" text-anchor="end" font-family="{MONO}" font-size="11" font-weight="700" fill="{val_fill}">{escape(val_str)}</text>'
        )

    body = f'''<g clip-path="url(#{cid})">
  <rect width="430" height="206" rx="18" fill="{t['card']}"/>
  <rect x="0" y="0" width="430" height="5" fill="{accent}"/>
  <rect x="0.5" y="0.5" width="429" height="205" rx="18" fill="none" stroke="{t['border']}"/>

  <rect x="22" y="18" width="{bw:.0f}" height="23" rx="11.5" fill="{soft}"/>
  <text x="{22 + bw / 2:.1f}" y="33.5" text-anchor="middle" font-size="11" font-weight="700" fill="{accent}">{escape(badge)}</text>

  <text x="22" y="65" font-size="16.5" font-weight="800" fill="{t['text']}">{escape(title)}</text>
  <text x="22" y="86" font-size="12.5" fill="{t['sub']}">{escape(line1)}</text>

{chr(10).join(bar_rows)}

  <line x1="22" y1="175" x2="408" y2="175" stroke="{t['border']}"/>
  <text x="22" y="193" font-family="{MONO}" font-size="10.5" fill="{t['muted']}">{escape(foot)}</text>
</g>'''
    return wrap_svg(430, 206, title, body, defs)


def render_principles(theme: str) -> str:
    t = THEMES[theme]
    items = [
        (
            "01",
            "실측과 자동 테스트로 확인",
            "응답 지연·캐시·GPU 트레이드오프를",
            "직접 측정해 기록하고 테스트로 검증합니다.",
            "보고서 8종 · pytest · CI",
            "blue",
            "blue_soft",
        ),
        (
            "02",
            "데이터 품질·누수 선점검",
            "보기 좋은 결과보다 학습 적합성을 우선해",
            "자동 QA·휴먼 QA·누수 0건을 확인합니다.",
            "QA 838/838 · Leakage 0",
            "emerald",
            "emerald_soft",
        ),
        (
            "03",
            "실패와 한계까지 코드와 일치",
            "효과 없던 실험과 제약을 수치로 남기고",
            "ERD·API·문서를 실제 코드와 맞춥니다.",
            "exp160~166 · PR #30",
            "violet",
            "violet_soft",
        ),
    ]
    panels = []
    for idx, (num, title, l1, l2, tag, ak, sk) in enumerate(items):
        gx = 20 + idx * 284
        accent = t[ak]
        soft = t[sk]
        tw = min(236.0, max(120.0, mono_width(tag, 10.5, bold=True) + 20))
        panels.append(f'''<g transform="translate({gx} 18)">
  <rect width="272" height="148" rx="15" fill="{t['tile']}" stroke="{t['border']}"/>
  <rect x="16" y="16" width="32" height="22" rx="11" fill="{soft}"/>
  <text x="32" y="31" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="700" fill="{accent}">{num}</text>
  <text x="56" y="31.5" font-size="13.8" font-weight="800" fill="{t['text']}">{escape(title)}</text>
  <text x="16" y="64" font-size="12.5" fill="{t['sub']}">{escape(l1)}</text>
  <text x="16" y="84" font-size="12.5" fill="{t['sub']}">{escape(l2)}</text>
  <rect x="16" y="106" width="{tw:.0f}" height="24" rx="7" fill="{t['card']}" stroke="{t['border']}"/>
  <text x="26" y="122" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{accent}">{escape(tag)}</text>
</g>''')

    body = f'''<rect width="880" height="184" rx="20" fill="{t['card']}" stroke="{t['border']}"/>
{"".join(panels)}'''
    return wrap_svg(880, 184, "How I Work", body)


def render_stack(theme: str) -> str:
    t = THEMES[theme]
    cols = [
        ("AI · Vision", "blue", "blue_soft", ["Python", "PyTorch", "YOLO11", "OpenCV", "scikit-learn", "Hugging Face", "MediaPipe"]),
        ("Backend · Serving", "emerald", "emerald_soft", ["FastAPI", "Django", "DRF", "Celery", "Redis", "JWT", "PostgreSQL", "REST API"]),
        ("Data · Infra", "violet", "violet_soft", ["Docker Compose", "Pandas", "NumPy", "Chart.js", "pytest", "Git / GitHub", "Linux"]),
    ]
    panels = []
    for idx, (heading, ak, sk, items) in enumerate(cols):
        gx = 20 + idx * 284
        accent = t[ak]
        soft = t[sk]
        hw = min(240.0, max(116.0, mono_width(heading, 11.5, bold=True) + 36))
        chip_svg = render_chips([(it, accent) for it in items], x=16, y=54, max_x=256, t=t, size=11, h=25, gap=6)
        panels.append(f'''<g transform="translate({gx} 18)">
  <rect width="272" height="162" rx="15" fill="{t['tile']}" stroke="{t['border']}"/>
  <rect x="16" y="16" width="{hw:.0f}" height="24" rx="12" fill="{soft}"/>
  <circle cx="28" cy="28" r="4" fill="{accent}"/>
  <text x="38" y="32" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{accent}">{escape(heading)}</text>
  {chip_svg}
</g>''')

    body = f'''<rect width="880" height="198" rx="20" fill="{t['card']}" stroke="{t['border']}"/>
{"".join(panels)}'''
    return wrap_svg(880, 198, "Tech Stack", body)


def build_all() -> None:
    files: dict[str, str] = {}
    for theme in ("light", "dark"):
        t = THEMES[theme]
        files[f"header-{theme}.svg"] = render_header(theme)
        files[f"btn-projects-{theme}.svg"] = render_button("Projects", theme, dot_color=t["blue"])
        files[f"btn-stack-{theme}.svg"] = render_button("Tech Stack", theme, dot_color=t["violet"])
        files[f"btn-portfolio-{theme}.svg"] = render_button("Portfolio Site", theme, primary=True)
        files[f"btn-email-{theme}.svg"] = render_button("Email", theme, dot_color=t["emerald"])
        files[f"btn-github-{theme}.svg"] = render_button("GitHub Repo", theme, dot_color=t["blue"])

        # Project 01 right panel
        p1_right = f'''
  <text x="18" y="28" font-family="{MONO}" font-size="11" font-weight="700" fill="{t['muted']}">UNSEEN SUBJECT LOSO</text>
  <text x="18" y="72" font-size="38" font-weight="800" letter-spacing="-1.2" fill="{t['blue']}">85.1<tspan font-size="20" font-weight="700">%</tspan></text>
  <rect x="18" y="84" width="220" height="8" rx="4" fill="{t['track']}"/>
  <rect x="18" y="84" width="187" height="8" rx="4" fill="{t['blue']}"/>
  <text x="18" y="114" font-size="12" font-weight="600" fill="{t['sub']}">측면 T02 테스트 <tspan font-family="{MONO}" font-weight="700" fill="{t['indigo']}">88.2%</tspan></text>
  <text x="18" y="135" font-size="12" font-weight="600" fill="{t['sub']}">특징 <tspan font-family="{MONO}" font-weight="700" fill="{t['text']}">1,226-D</tspan> · <tspan font-family="{MONO}" font-weight="700" fill="{t['text']}">2,940</tspan> 클립</text>
  <text x="18" y="156" font-family="{MONO}" font-size="11" font-weight="600" fill="{t['emerald']}">✓ Docker 5 Services · SSRF 방어</text>'''

        files[f"project-vision-{theme}.svg"] = render_project_card(
            num="01",
            title="Vision Action Platform",
            badge="6인 팀 · AI 서빙 & 웹",
            desc1="YOLO11 Pose 관절(1,226-D)로 17종 동작·이상행동을 추론하고 스켈레톤 합성 영상을 생성하는",
            desc2="Django/DRF · FastAPI · Celery · Redis · PostgreSQL 5-컨테이너 비동기 웹 플랫폼입니다.",
            tags=["YOLO11 Pose", "Random Forest", "Django/DRF", "FastAPI", "Celery", "Redis", "PostgreSQL"],
            accent_key="blue",
            soft_key="blue_soft",
            right_panel=p1_right,
            theme=theme,
        )

        # Project 02 right panel (Sync vs Async visual bar comparison!)
        p2_right = f'''
  <text x="18" y="28" font-family="{MONO}" font-size="11" font-weight="700" fill="{t['muted']}">HTTP 응답 시간 단축</text>
  <text x="18" y="70" font-size="35" font-weight="800" letter-spacing="-1.2" fill="{t['emerald']}">-80.95<tspan font-size="19" font-weight="700">%</tspan></text>
  <text x="18" y="96" font-family="{MONO}" font-size="10.5" fill="{t['muted']}">Sync  210 ms</text>
  <rect x="104" y="87" width="134" height="10" rx="5" fill="{t['track']}"/>
  <rect x="104" y="87" width="134" height="10" rx="5" fill="{t['muted']}" opacity="0.55"/>
  <text x="18" y="118" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{t['emerald']}">Async  40 ms</text>
  <rect x="104" y="109" width="134" height="10" rx="5" fill="{t['track']}"/>
  <rect x="104" y="109" width="26" height="10" rx="5" fill="{t['emerald']}"/>
  <text x="18" y="142" font-size="11.5" font-weight="600" fill="{t['sub']}">RTX 3060 순수 추론 <tspan font-family="{MONO}" font-weight="700" fill="{t['teal']}">22.15 ms</tspan></text>
  <text x="18" y="160" font-family="{MONO}" font-size="11" font-weight="600" fill="{t['emerald']}">✓ 기술 보고서 8종 문서화</text>'''

        files[f"project-beans-{theme}.svg"] = render_project_card(
            num="02",
            title="FastAPI ResNet-18 동기·비동기 AI 서빙",
            badge="단독 구현 · 서빙 벤치마크",
            desc1="콩잎 질병 3클래스 ResNet-18 모델을 동기 API와 Celery·Redis 비동기 워커로 이중 구현하고,",
            desc2="응답 시간과 캐시 효과를 측정해 기술 보고서 8종으로 정리했습니다.",
            tags=["ResNet-18", "FastAPI", "Celery", "Redis", "PostgreSQL", "Docker"],
            accent_key="emerald",
            soft_key="emerald_soft",
            right_panel=p2_right,
            theme=theme,
        )

        # Project 03 right panel (QA pass-rate bars + Leakage check)
        p3_right = f'''
  <text x="18" y="26" font-family="{MONO}" font-size="11" font-weight="700" fill="{t['muted']}">DATA QA · 5 METHODS</text>
  <text x="18" y="54" font-size="11" font-weight="600" fill="{t['sub']}">Day 01 Aug</text>
  <text x="238" y="54" text-anchor="end" font-family="{MONO}" font-size="11" font-weight="700" fill="{t['emerald']}">838/838</text>
  <rect x="18" y="61" width="220" height="7" rx="3.5" fill="{t['track']}"/>
  <rect x="18" y="61" width="220" height="7" rx="3.5" fill="{t['emerald']}"/>

  <text x="18" y="88" font-size="11" font-weight="600" fill="{t['sub']}">Day 02 Apple</text>
  <text x="238" y="88" text-anchor="end" font-family="{MONO}" font-size="11" font-weight="700" fill="{t['violet']}">38/40</text>
  <rect x="18" y="95" width="220" height="7" rx="3.5" fill="{t['track']}"/>
  <rect x="18" y="95" width="209" height="7" rx="3.5" fill="{t['violet']}"/>

  <text x="18" y="122" font-size="11" font-weight="600" fill="{t['sub']}">Day 02 Banana</text>
  <text x="238" y="122" text-anchor="end" font-family="{MONO}" font-size="11" font-weight="700" fill="{t['pink']}">37/39</text>
  <rect x="18" y="129" width="220" height="7" rx="3.5" fill="{t['track']}"/>
  <rect x="18" y="129" width="209" height="7" rx="3.5" fill="{t['pink']}"/>

  <text x="18" y="158" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{t['violet']}">✓ Leakage 0건 · 중복 4건 검출</text>'''

        files[f"project-synthetic-{theme}.svg"] = render_project_card(
            num="03",
            title="Synthetic Data & Generative Lab",
            badge="단독 구현 · 생성모델 & QA",
            desc1="과일 이미지로 증강 · VAE · GAN · WGAN-GP · Diffusion 5종을 비교하고,",
            desc2="이미지 품질 자동 점검과 데이터 누수 검증 스크립트를 만들었습니다.",
            tags=["PyTorch", "VAE", "GAN", "WGAN-GP", "Diffusion", "Data QA"],
            accent_key="violet",
            soft_key="violet_soft",
            right_panel=p3_right,
            theme=theme,
        )

        files[f"other-kimchi-{theme}.svg"] = render_small_card(
            title="조각김치(배추) 이물검출 시스템",
            badge="6인 팀 · AI 서빙 · 화면 · 모델 실험",
            line1="FastAPI·화면 6종 초안 구현 및 YOLO11 개선 실험 (Val 104장 mAP50-95)",
            bars=[
                ("P2 검출층 (제외)", "0.724", 0.724, False),
                ("박스 손실 강화 (단일)", "0.780", 0.780, False),
                ("3모델 앙상블 (WBF)", "0.802", 0.802, True),
            ],
            foot="YOLO11 · FastAPI · Django/DRF · PR #30 Merged",
            accent_key="amber",
            soft_key="amber_soft",
            theme=theme,
        )

        files[f"other-bodyhero-{theme}.svg"] = render_small_card(
            title="Body Hero (졸업작품 · 학사논문 공동저자)",
            badge="7종 동작 데이터(1,105개) 구축·학습 · 몬스터 디자인",
            line1="단일 웹캠 1D-CNN 실시간 2D 복싱 게임 · 협성대 졸업논문 (2026.10)",
            bars=[
                ("5겹 교차검증 (미지 녹화)", "87–91%", 0.89, False),
                ("녹화 단위 홀드아웃", "99.03%", 0.99, True),
                ("CPU 프레임 추론", "~11 ms", 0.90, False),
            ],
            foot="MediaPipe Pose · 1D-CNN · 66,300 Frames · v1.1.0",
            accent_key="pink",
            soft_key="pink_soft",
            theme=theme,
        )

        files[f"how-i-work-{theme}.svg"] = render_principles(theme)
        files[f"stack-{theme}.svg"] = render_stack(theme)

    digest = hashlib.sha256("".join(files[k] for k in sorted(files)).encode("utf-8")).hexdigest()[:8]
    if ASSETS_ROOT.exists():
        shutil.rmtree(ASSETS_ROOT)
    out_dir = ASSETS_ROOT / digest
    out_dir.mkdir(parents=True, exist_ok=True)
    for name, content in files.items():
        (out_dir / name).write_text(content, encoding="utf-8")

    # Auto-update asset hash in README.md
    if README_PATH.exists():
        readme_text = README_PATH.read_text(encoding="utf-8")
        updated = re.sub(r"assets/[0-9a-f]{8}/", f"assets/{digest}/", readme_text)
        README_PATH.write_text(updated, encoding="utf-8")

    print(f"Generated {len(files)} SVGs in assets/{digest}/ and synced README.md")


if __name__ == "__main__":
    build_all()
