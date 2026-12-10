"""Generate light/dark SVG cards and buttons for Sangwoo Son's GitHub Profile README."""

from __future__ import annotations

import hashlib
import shutil
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS_ROOT = ROOT / "assets"

THEMES = {
    "light": {
        "bg": "#ffffff",
        "card_bg": "#f8fafc",
        "border": "#e2e8f0",
        "title": "#0f172a",
        "subtitle": "#334155",
        "muted": "#64748b",
        "accent": "#2563eb",
        "accent_soft": "#dbeafe",
        "accent_text": "#1d4ed8",
        "emerald_soft": "#d1fae5",
        "emerald_text": "#047857",
        "pill_bg": "#f1f5f9",
        "pill_border": "#cbd5e1",
        "pill_text": "#334155",
        "btn_bg": "#0f172a",
        "btn_text": "#ffffff",
        "btn_sec_bg": "#ffffff",
        "btn_sec_border": "#cbd5e1",
        "btn_sec_text": "#0f172a",
        "grid": "#e2e8f0",
    },
    "dark": {
        "bg": "#0d1117",
        "card_bg": "#161b22",
        "border": "#30363d",
        "title": "#f0f6fc",
        "subtitle": "#c9d1d9",
        "muted": "#8b949e",
        "accent": "#60a5fa",
        "accent_soft": "#1e3a5f",
        "accent_text": "#93c5fd",
        "emerald_soft": "#064e3b",
        "emerald_text": "#6ee7b7",
        "pill_bg": "#21262d",
        "pill_border": "#30363d",
        "pill_text": "#c9d1d9",
        "btn_bg": "#f0f6fc",
        "btn_text": "#0d1117",
        "btn_sec_bg": "#161b22",
        "btn_sec_border": "#30363d",
        "btn_sec_text": "#f0f6fc",
        "grid": "#21262d",
    },
}

FONT = "'Pretendard', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Noto Sans KR', sans-serif"
MONO = "'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"


def render_header(theme: str) -> str:
    c = THEMES[theme]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="196" viewBox="0 0 880 196" fill="none">
  <rect x="0.5" y="0.5" width="879" height="195" rx="16" fill="{c['card_bg']}" stroke="{c['border']}"/>
  <rect x="0.5" y="0.5" width="6" height="195" rx="3" fill="{c['accent']}"/>
  <g opacity="0.45">
    <circle cx="810" cy="48" r="3" fill="{c['accent']}"/>
    <circle cx="834" cy="48" r="3" fill="{c['border']}"/>
    <circle cx="810" cy="72" r="3" fill="{c['border']}"/>
    <circle cx="834" cy="72" r="3" fill="{c['accent']}"/>
    <circle cx="786" cy="72" r="3" fill="{c['border']}"/>
    <circle cx="834" cy="96" r="3" fill="{c['border']}"/>
  </g>
  <rect x="36" y="28" width="166" height="24" rx="12" fill="{c['accent_soft']}"/>
  <text x="119" y="44" text-anchor="middle" font-family="{MONO}" font-size="11.5" font-weight="600" fill="{c['accent_text']}">AI · VISION · SERVING</text>
  <text x="36" y="92" font-family="{FONT}" font-size="30" font-weight="700" fill="{c['title']}">손상우</text>
  <text x="136" y="92" font-family="{FONT}" font-size="21" font-weight="500" fill="{c['muted']}">Sangwoo Son</text>
  <text x="36" y="128" font-family="{FONT}" font-size="15.5" font-weight="500" fill="{c['subtitle']}">Vision AI 모델 학습부터 FastAPI · Django · Docker 서빙까지 연결하는 개발자입니다.</text>
  <text x="36" y="158" font-family="{MONO}" font-size="12.5" fill="{c['muted']}">Pose Estimation  ·  Action Recognition  ·  Async Model Serving  ·  Synthetic Data</text>
</svg>
'''


def render_button(label: str, theme: str, primary: bool = False) -> str:
    c = THEMES[theme]
    width = max(104, int(len(label) * 9.5 + 36))
    bg = c["btn_bg"] if primary else c["btn_sec_bg"]
    border = c["btn_bg"] if primary else c["btn_sec_border"]
    fg = c["btn_text"] if primary else c["btn_sec_text"]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="36" viewBox="0 0 {width} 36" fill="none">
  <rect x="0.5" y="0.5" width="{width - 1}" height="35" rx="9" fill="{bg}" stroke="{border}"/>
  <text x="{width / 2}" y="22.5" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="600" fill="{fg}">{escape(label)}</text>
</svg>
'''


def render_project_card(
    num: str,
    title: str,
    badge: str,
    summary_1: str,
    summary_2: str,
    metrics: list[str],
    tags: list[str],
    theme: str,
) -> str:
    c = THEMES[theme]
    # Metric pills row
    metric_svg = []
    mx = 36
    for m in metrics:
        w = max(92, int(sum(11.5 if ord(ch) > 127 else 7.2 for ch in m) + 22))
        metric_svg.append(
            f'<rect x="{mx}" y="114" width="{w}" height="26" rx="7" fill="{c["emerald_soft"]}"/>'
            f'<text x="{mx + w / 2}" y="131" text-anchor="middle" font-family="{FONT}" font-size="12" font-weight="600" fill="{c["emerald_text"]}">{escape(m)}</text>'
        )
        mx += w + 8

    # Tech pills row
    tag_svg = []
    tx = 36
    for t in tags:
        w = max(56, int(len(t) * 7.6 + 20))
        tag_svg.append(
            f'<rect x="{tx}" y="152" width="{w}" height="23" rx="6" fill="{c["pill_bg"]}" stroke="{c["pill_border"]}"/>'
            f'<text x="{tx + w / 2}" y="167.5" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{c["pill_text"]}">{escape(t)}</text>'
        )
        tx += w + 7

    badge_w = max(90, int(sum(11 if ord(ch) > 127 else 7 for ch in badge) + 22))
    badge_x = 880 - 32 - badge_w

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="194" viewBox="0 0 880 194" fill="none">
  <rect x="0.5" y="0.5" width="879" height="193" rx="14" fill="{c['card_bg']}" stroke="{c['border']}"/>
  <text x="36" y="42" font-family="{MONO}" font-size="13" font-weight="700" fill="{c['accent']}">{escape(num)}</text>
  <text x="64" y="42" font-family="{FONT}" font-size="20" font-weight="700" fill="{c['title']}">{escape(title)}</text>
  <rect x="{badge_x}" y="22" width="{badge_w}" height="25" rx="12" fill="{c['accent_soft']}"/>
  <text x="{badge_x + badge_w / 2}" y="38.5" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{c['accent_text']}">{escape(badge)}</text>
  <text x="36" y="74" font-family="{FONT}" font-size="14" fill="{c['subtitle']}">{escape(summary_1)}</text>
  <text x="36" y="96" font-family="{FONT}" font-size="14" fill="{c['subtitle']}">{escape(summary_2)}</text>
  {"".join(metric_svg)}
  {"".join(tag_svg)}
</svg>
'''


def render_small_card(
    title: str,
    role: str,
    line1: str,
    line2: str,
    foot: str,
    theme: str,
) -> str:
    c = THEMES[theme]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="430" height="148" viewBox="0 0 430 148" fill="none">
  <rect x="0.5" y="0.5" width="429" height="147" rx="14" fill="{c['card_bg']}" stroke="{c['border']}"/>
  <text x="24" y="34" font-family="{FONT}" font-size="16.5" font-weight="700" fill="{c['title']}">{escape(title)}</text>
  <text x="24" y="55" font-family="{FONT}" font-size="12" font-weight="600" fill="{c['accent']}">{escape(role)}</text>
  <text x="24" y="83" font-family="{FONT}" font-size="13" fill="{c['subtitle']}">{escape(line1)}</text>
  <text x="24" y="103" font-family="{FONT}" font-size="13" fill="{c['subtitle']}">{escape(line2)}</text>
  <text x="24" y="129" font-family="{MONO}" font-size="11.5" fill="{c['muted']}">{escape(foot)}</text>
</svg>
'''


def render_stack(theme: str) -> str:
    c = THEMES[theme]
    rows = [
        ("AI · Vision", ["Python", "PyTorch", "YOLO11 Pose", "OpenCV", "ResNet-18", "scikit-learn"]),
        ("Backend · Serving", ["FastAPI", "Django", "DRF", "Celery", "Redis", "PostgreSQL"]),
        ("Data · Infra", ["Docker Compose", "Pandas", "NumPy", "Chart.js", "Git / GitHub", "WSL2 Ubuntu"]),
    ]
    body = []
    y = 38
    for label, items in rows:
        body.append(
            f'<text x="32" y="{y + 16}" font-family="{MONO}" font-size="12.5" font-weight="700" fill="{c["accent"]}">{escape(label)}</text>'
        )
        px = 196
        for item in items:
            w = max(66, int(len(item) * 7.8 + 22))
            body.append(
                f'<rect x="{px}" y="{y - 2}" width="{w}" height="26" rx="7" fill="{c["pill_bg"]}" stroke="{c["pill_border"]}"/>'
                f'<text x="{px + w / 2}" y="{y + 15}" text-anchor="middle" font-family="{MONO}" font-size="11.5" fill="{c["pill_text"]}">{escape(item)}</text>'
            )
            px += w + 8
        y += 46

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="176" viewBox="0 0 880 176" fill="none">
  <rect x="0.5" y="0.5" width="879" height="175" rx="14" fill="{c['card_bg']}" stroke="{c['border']}"/>
  {"".join(body)}
</svg>
'''


def build_all() -> None:
    files: dict[str, str] = {}
    for theme in ("light", "dark"):
        files[f"header-{theme}.svg"] = render_header(theme)
        files[f"btn-projects-{theme}.svg"] = render_button("Projects", theme, primary=False)
        files[f"btn-stack-{theme}.svg"] = render_button("Tech Stack", theme, primary=False)
        files[f"btn-portfolio-{theme}.svg"] = render_button("Portfolio Site", theme, primary=True)
        files[f"btn-email-{theme}.svg"] = render_button("Email", theme, primary=False)
        files[f"btn-github-{theme}.svg"] = render_button("GitHub Repo", theme, primary=False)

        files[f"project-vision-{theme}.svg"] = render_project_card(
            num="01",
            title="Vision Action Platform",
            badge="단독 설계 · AI 서빙 & 웹",
            summary_1="YOLO11 Pose 관절 추출(1,226-D) 기반 17종 동작·이상행동 추론부터 스켈레톤 합성 영상 생성까지,",
            summary_2="Django/DRF · FastAPI · Celery · Redis · PostgreSQL 5-컨테이너 비동기 파이프라인을 단독 구축했습니다.",
            metrics=["Unseen LOSO 85.1%", "SSRF 방어 · 예외 처리", "Docker 5개 서비스"],
            tags=["YOLO11 Pose", "Random Forest", "Django/DRF", "FastAPI", "Celery", "Redis", "PostgreSQL"],
            theme=theme,
        )
        files[f"project-beans-{theme}.svg"] = render_project_card(
            num="02",
            title="FastAPI ResNet-18 동기·비동기 AI 서빙",
            badge="단독 구현 · 서빙 벤치마크",
            summary_1="콩잎 질병 3클래스 ResNet-18 모델을 동기 API와 Celery·Redis 비동기 워커 구조로 이중 구현하고,",
            summary_2="조건별 지연 시간과 캐시 효율을 실측 비교해 아키텍처·성능 기술 보고서 8종으로 정리했습니다.",
            metrics=["비동기 HTTP 응답 80.95% 단축", "GPU 추론 22.15 ms", "기술 보고서 8종"],
            tags=["ResNet-18", "FastAPI", "Celery", "Redis", "PostgreSQL", "Docker"],
            theme=theme,
        )
        files[f"project-synthetic-{theme}.svg"] = render_project_card(
            num="03",
            title="Synthetic Data & Generative Lab",
            badge="단독 구현 · 생성모델 & QA",
            summary_1="동일 기준선에서 Augmentation · VAE · GAN · WGAN-GP · Diffusion 5종 합성 기법을 비교하고,",
            summary_2="이미지 품질 자동 점검(QA) 및 Train/Val/Test 데이터 누수(Leakage) 검증 파이프라인을 구축했습니다.",
            metrics=["생성 기법 5종 비교 실험", "자동 QA · Leakage 검증"],
            tags=["PyTorch", "VAE", "GAN", "WGAN-GP", "Diffusion", "Data QA"],
            theme=theme,
        )

        files[f"other-kimchi-{theme}.svg"] = render_small_card(
            title="조각김치(배추) 이물검출 시스템",
            role="팀 프로젝트 · Data-Centric QA · 라벨링 검수",
            line1="YOLO11 이물 검출 모델의 학습 데이터 라벨링 및",
            line2="휴먼 QA(오라벨·경계 케이스 검수)로 데이터 품질 기준을 정립했습니다.",
            foot="YOLO11 · Data Labeling · Human QA · FastAPI",
            theme=theme,
        )
        files[f"other-bodyhero-{theme}.svg"] = render_small_card(
            title="Body Hero (졸업작품 · 학사논문 공동저자)",
            role="7종 동작 데이터(1,105개) 구축·학습 · 몬스터 디자인",
            line1="단일 웹캠 1D-CNN 실시간 2D 복싱 게임(99.03%, ~11ms CPU)",
            line2="협성대 컴공 학사학위 졸업논문 공동저자 (2026.10)",
            foot="MediaPipe Pose · 1D-CNN · Godot 4 · Thesis",
            theme=theme,
        )

        files[f"stack-{theme}.svg"] = render_stack(theme)

    digest = hashlib.sha256("".join(files[k] for k in sorted(files)).encode("utf-8")).hexdigest()[:8]
    if ASSETS_ROOT.exists():
        shutil.rmtree(ASSETS_ROOT)
    out_dir = ASSETS_ROOT / digest
    out_dir.mkdir(parents=True, exist_ok=True)
    for name, content in files.items():
        (out_dir / name).write_text(content, encoding="utf-8")
    print(f"Generated {len(files)} SVGs in assets/{digest}/")


if __name__ == "__main__":
    build_all()
