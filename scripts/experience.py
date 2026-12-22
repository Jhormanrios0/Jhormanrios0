"""Generator for assets/generated/experience-{theme}.svg.

Renders Engineering Experience as a 1200x690 2x4 sci-fi HUD capability matrix
with bespoke domain icons, sequential spotlight wave, central PCB spine, and
a bottom Currently Exploring R&D radar dock.
"""

from __future__ import annotations

from typing import Any

from svg_utils import FONT_MONO, FONT_SANS, esc, svg_open

_DOMAINS: list[dict[str, str]] = [
    {
        "id": "01",
        "tag": "CORE",
        "title": "Software Development",
        "line1": "Web apps, admin platforms, reusable components",
        "line2": "& maintainable production codebases.",
    },
    {
        "id": "02",
        "tag": "UI/UX",
        "title": "Frontend Engineering",
        "line1": "Responsive interfaces, complex forms, dashboards,",
        "line2": "SEO & component-driven UI systems.",
    },
    {
        "id": "03",
        "tag": "AUTO",
        "title": "Automation & Data",
        "line1": "PowerShell, Python analytics & reporting, Google",
        "line2": "Apps Script, backups & DevTools audits.",
    },
    {
        "id": "04",
        "tag": "DATA",
        "title": "Systems, APIs & Data",
        "line1": "REST APIs, WebSockets, PostgreSQL, SQL,",
        "line2": "Cloudflare edge & real-time sync.",
    },
    {
        "id": "05",
        "tag": "INFRA",
        "title": "Enterprise & Infrastructure",
        "line1": "Microsoft SharePoint portals, .NET, IIS hosting,",
        "line2": "virtual machines & institutional portals.",
    },
    {
        "id": "06",
        "tag": "ARCH",
        "title": "Architecture & Scalability",
        "line1": "Scalable web architecture, clean separation",
        "line2": "of concerns & solid relational data models.",
    },
    {
        "id": "07",
        "tag": "SEC",
        "title": "App & Repo Security",
        "line1": "Hardened GitHub Actions, SHA pinning, least-",
        "line2": "privilege permissions & Dependabot.",
    },
    {
        "id": "08",
        "tag": "AI",
        "title": "AI-Assisted Engineering",
        "line1": "AI agents, MCP workflows, prompt engineering",
        "line2": "& automated technical diagnostics.",
    },
]

_EXPLORING: list[tuple[str, int]] = [
    ("AI-Assisted Engineering", 208),
    ("AI Agents & MCP", 162),
    ("Business Process Automation", 242),
    ("Edge & Distributed Systems", 232),
]


def _chamfer_rect(x: int, y: int, w: int, h: int, ch: int) -> str:
    """Return polygon points string for a chamfered rectangle."""
    return (
        f"{x + ch},{y} {x + w - ch},{y} {x + w},{y + ch} "
        f"{x + w},{y + h - ch} {x + w - ch},{y + h} {x + ch},{y + h} "
        f"{x},{y + h - ch} {x},{y + ch}"
    )


def _domain_icon(domain_id: str, color: str) -> str:
    """Return a crisp 24x24 inline SVG glyph for an engineering domain."""
    if domain_id == "01":
        return (
            f'<rect x="2" y="3" width="20" height="14" rx="2.5" fill="none" stroke="{color}" stroke-width="1.6" />'
            f'<line x1="2" y1="8" x2="22" y2="8" stroke="{color}" stroke-width="1.3" />'
            f'<circle cx="5.5" cy="5.5" r="1" fill="{color}" />'
            f'<circle cx="8.8" cy="5.5" r="1" fill="{color}" />'
            f'<path d="M8 12.5 L6 14 L8 15.5 M16 12.5 L18 14 L16 15.5 M13 11.5 L11 16.5" '
            f'fill="none" stroke="{color}" stroke-width="1.4" stroke-linecap="round" />'
        )
    if domain_id == "02":
        return (
            f'<rect x="2" y="3" width="20" height="18" rx="2.5" fill="none" stroke="{color}" stroke-width="1.5" />'
            f'<rect x="5" y="6" width="14" height="5" rx="1" fill="{color}" opacity="0.35" />'
            f'<rect x="5" y="13" width="6" height="5" rx="1" fill="{color}" />'
            f'<rect x="13" y="13" width="6" height="5" rx="1" fill="none" stroke="{color}" stroke-width="1.3" />'
        )
    if domain_id == "03":
        return (
            f'<circle cx="12" cy="12" r="7" fill="none" stroke="{color}" stroke-width="2.6" stroke-dasharray="3 3" />'
            f'<circle cx="12" cy="12" r="3" fill="{color}" />'
            f'<path d="M12 2 V5 M12 19 V22 M2 12 H5 M19 12 H22" stroke="{color}" stroke-width="1.4" stroke-linecap="round" />'
        )
    if domain_id == "04":
        return (
            f'<ellipse cx="12" cy="6" rx="7.5" ry="2.8" fill="none" stroke="{color}" stroke-width="1.5" />'
            f'<path d="M4.5 6 V18 C4.5 19.6 7.9 20.8 12 20.8 C16.1 20.8 19.5 19.6 19.5 18 V6" '
            f'fill="none" stroke="{color}" stroke-width="1.5" />'
            f'<path d="M4.5 12 C4.5 13.6 7.9 14.8 12 14.8 C16.1 14.8 19.5 13.6 19.5 12" '
            f'fill="none" stroke="{color}" stroke-width="1.3" />'
        )
    if domain_id == "05":
        return (
            f'<rect x="3" y="3" width="18" height="7" rx="1.8" fill="none" stroke="{color}" stroke-width="1.5" />'
            f'<rect x="3" y="14" width="18" height="7" rx="1.8" fill="none" stroke="{color}" stroke-width="1.5" />'
            f'<circle cx="6.5" cy="6.5" r="1.2" fill="{color}" />'
            f'<circle cx="6.5" cy="17.5" r="1.2" fill="{color}" />'
            f'<line x1="10" y1="6.5" x2="18" y2="6.5" stroke="{color}" stroke-width="1.3" stroke-linecap="round" />'
            f'<line x1="10" y1="17.5" x2="18" y2="17.5" stroke="{color}" stroke-width="1.3" stroke-linecap="round" />'
        )
    if domain_id == "06":
        return (
            f'<polygon points="12,2.5 21,7.5 21,16.5 12,21.5 3,16.5 3,7.5" '
            f'fill="none" stroke="{color}" stroke-width="1.5" stroke-linejoin="round" />'
            f'<path d="M3 7.5 L12 12.5 L21 7.5 M12 12.5 V21.5" fill="none" stroke="{color}" stroke-width="1.2" />'
            f'<circle cx="12" cy="12.5" r="2" fill="{color}" />'
        )
    if domain_id == "07":
        return (
            f'<path d="M12 2.2 L20 5.4 V11.8 C20 16.8 16.5 20.2 12 21.8 '
            f'C7.5 20.2 4 16.8 4 11.8 V5.4 Z" fill="none" stroke="{color}" stroke-width="1.6" stroke-linejoin="round" />'
            f'<path d="M8.2 12.2 L10.8 14.8 L16 9.2" fill="none" stroke="{color}" stroke-width="1.8" '
            'stroke-linecap="round" stroke-linejoin="round" />'
        )
    return (
        f'<path d="M12 2 L14.2 9.4 L21.6 11.6 L14.2 13.8 L12 21.2 L9.8 13.8 '
        f'L2.4 11.6 L9.8 9.4 Z" fill="{color}" opacity="0.92" />'
        f'<circle cx="18.5" cy="5.5" r="1.4" fill="{color}" />'
        f'<circle cx="5.5" cy="18.5" r="1.4" fill="{color}" />'
    )


def render_experience(theme: dict[str, Any]) -> str:
    """Render the 2x4 Engineering Experience HUD capability matrix and R&D dock."""
    w, h = 1200, 690
    t = theme
    is_light = t.get("name") == "light"
    palette = (
        ["#0891B2", "#0284C7", "#059669", "#7C3AED", "#2563EB", "#D97706", "#DB2777", "#0891B2"]
        if is_light
        else ["#22D3EE", "#38BDF8", "#34D399", "#A855F7", "#3B82F6", "#F59E0B", "#F472B6", "#22D3EE"]
    )
    well_fill = "#E2E8F0" if is_light else "#0B1626"
    card_bot = "#F8FAFC" if is_light else "#0B1625"

    parts = [
        svg_open(
            w,
            h,
            "Engineering Experience — Capability Matrix",
            "Eight practical engineering domains and four active R&D exploration tracks in a unified HUD matrix.",
        ),
        "  <defs>",
        f'    <linearGradient id="exp-bg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="{t["bg"]}" /><stop offset="100%" stop-color="{t["surface"]}" /></linearGradient>',
        f'    <linearGradient id="exp-card" x1="0%" y1="0%" x2="0%" y2="100%"><stop offset="0%" stop-color="{t["surface"]}" stop-opacity="{"0.98" if is_light else "0.94"}" /><stop offset="100%" stop-color="{card_bot}" stop-opacity="0.98" /></linearGradient>',
        f'    <radialGradient id="exp-glow" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="{t["accent"]}" stop-opacity="{"0.09" if is_light else "0.15"}" /><stop offset="65%" stop-color="{t["primary"]}" stop-opacity="0.04" /><stop offset="100%" stop-color="{t["bg"]}" stop-opacity="0" /></radialGradient>',
        f'    <linearGradient id="exp-pkt" x1="0%" y1="0%" x2="0%" y2="100%"><stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0" /><stop offset="100%" stop-color="{t["accent"]}" stop-opacity="1" /></linearGradient>',
        f'    <pattern id="exp-grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M 40 0 L 0 0 0 40" fill="none" stroke="{t["grid"]}" stroke-width="0.9" stroke-opacity="{"0.45" if is_light else "0.38"}" /></pattern>',
        "  </defs>",
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#exp-bg)" stroke="{t["border"]}" stroke-width="1.5" />',
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#exp-grid)" />',
        '  <ellipse cx="600" cy="345" rx="520" ry="270" fill="url(#exp-glow)"><animate attributeName="opacity" values="0.65;1;0.65" dur="6s" repeatCount="indefinite" /></ellipse>',
        f'  <path d="M 18 44 V 18 H 44" fill="none" stroke="{t["accent"]}" stroke-width="2" stroke-linecap="round" opacity="0.78" />',
        f'  <path d="M {w - 44} 18 H {w - 18} V 44" fill="none" stroke="{t["accent"]}" stroke-width="2" stroke-linecap="round" opacity="0.78" />',
        f'  <path d="M 18 {h - 44} V {h - 18} H 44" fill="none" stroke="{t["secondary"]}" stroke-width="2" stroke-linecap="round" opacity="0.78" />',
        f'  <path d="M {w - 44} {h - 18} H {w - 18} V {h - 44}" fill="none" stroke="{t["secondary"]}" stroke-width="2" stroke-linecap="round" opacity="0.78" />',
        "",
        "  <!-- Header -->",
        f'  <text x="36" y="36" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="12.5" font-weight="600" letter-spacing="1.4">ENGINEERING CAPABILITIES · PRACTICAL DOMAIN MATRIX</text>',
        f'  <text x="36" y="70" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="32" font-weight="700" letter-spacing="-0.4">Engineering Experience</text>',
        f'  <text x="36" y="92" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="14.5">Production systems, automation tooling, architecture &amp; enterprise modernization</text>',
        f'  <rect x="868" y="26" width="300" height="38" rx="9" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.2" />',
        f'  <circle cx="890" cy="45" r="4.2" fill="{t["accent"]}"><animate attributeName="opacity" values="0.35;1;0.35" dur="2.1s" repeatCount="indefinite" /></circle>',
        f'  <text x="906" y="49.5" fill="{t["text_primary"]}" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" letter-spacing="0.4">8 CORE DOMAINS · 4 R&amp;D TRACKS</text>',
        "",
        "  <!-- Central Vertical PCB Spine -->",
        f'  <line x1="600" y1="140" x2="600" y2="580" stroke="{t["border"]}" stroke-width="2" />',
        f'  <line x1="600" y1="140" x2="600" y2="580" stroke="{t["accent"]}" stroke-width="1.6" stroke-dasharray="12 18" opacity="0.72"><animate attributeName="stroke-dashoffset" from="0" to="-60" dur="3.2s" repeatCount="indefinite" /></line>',
        f'  <g><rect x="-1.5" y="-24" width="3" height="24" rx="1.5" fill="url(#exp-pkt)" /><circle cx="0" cy="0" r="3" fill="{t["accent"]}" /><animateTransform attributeName="transform" type="translate" values="600 140;600 580" dur="4.6s" repeatCount="indefinite" /></g>',
    ]

    for r_idx, sy in enumerate((168, 296, 424, 552)):
        parts.extend([
            f'  <line x1="586" y1="{sy}" x2="614" y2="{sy}" stroke="{t["border"]}" stroke-width="1.8" />',
            f'  <circle cx="600" cy="{sy}" r="2.8" fill="{palette[r_idx * 2]}"><animate attributeName="opacity" values="0.3;1;0.3" dur="2.2s" begin="{r_idx * 0.4:.1f}s" repeatCount="indefinite" /></circle>',
        ])

    col_w, row_h, gap_x, gap_y = 554, 112, 28, 16
    for idx, d in enumerate(_DOMAINS):
        col = idx % 2
        row = idx // 2
        cx = 32 + col * (col_w + gap_x)
        cy = 112 + row * (row_h + gap_y)
        accent = palette[idx]
        scan_dur = f"{5.0 + (idx % 4) * 0.5:.1f}"

        if idx == 0:
            anim_stroke = (
                f'<animate attributeName="stroke" values="{t["border"]};{accent};{accent};{t["border"]};{t["border"]}" '
                'keyTimes="0;0.015;0.110;0.125;1" dur="9.6s" repeatCount="indefinite" />'
            )
        else:
            t0 = f"{idx / 8 - 0.015:.3f}"
            t1 = f"{idx / 8:.3f}"
            t2 = f"{min(0.970, (idx + 1) / 8 - 0.015):.3f}"
            t3 = f"{min(0.985, (idx + 1) / 8):.3f}"
            anim_stroke = (
                f'<animate attributeName="stroke" values="{t["border"]};{t["border"]};{accent};{accent};{t["border"]};{t["border"]}" '
                f'keyTimes="0;{t0};{t1};{t2};{t3};1" dur="9.6s" repeatCount="indefinite" />'
            )

        parts.extend([
            "",
            f'  <!-- Domain {d["id"]}: {esc(d["title"])} -->',
            f'  <polygon points="{_chamfer_rect(cx, cy, col_w, row_h, 10)}" fill="url(#exp-card)" stroke="{t["border"]}" stroke-width="1.3">{anim_stroke}</polygon>',
            f'  <rect x="{cx}" y="{cy + 18}" width="3.5" height="76" rx="1.5" fill="{accent}" />',
            f'  <rect x="{cx + 20}" y="{cy - 1.2:.1f}" width="52" height="2.4" rx="1.2" fill="{accent}"><animate attributeName="x" values="{cx + 20};{cx + 482};{cx + 20}" dur="{scan_dur}s" begin="{idx * 0.3:.1f}s" repeatCount="indefinite" /></rect>',
            f'  <rect x="{cx + 18}" y="{cy + 22}" width="44" height="44" rx="9" fill="{well_fill}" stroke="{accent}" stroke-width="1" stroke-opacity="0.55" />',
            f'  <g transform="translate({cx + 28}, {cy + 32})">{_domain_icon(d["id"], accent)}</g>',
            f'  <rect x="{cx + 464}" y="{cy + 18}" width="72" height="22" rx="5" fill="{well_fill}" stroke="{accent}" stroke-width="0.9" stroke-opacity="0.65" />',
            f'  <text x="{cx + 500}" y="{cy + 33}" text-anchor="middle" fill="{accent}" font-family="{FONT_MONO}" font-size="10" font-weight="700" letter-spacing="0.5">{d["id"]}·{d["tag"]}</text>',
            f'  <text x="{cx + 76}" y="{cy + 37}" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="16.5" font-weight="700">{esc(d["title"])}</text>',
            f'  <text x="{cx + 76}" y="{cy + 61}" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="13">{esc(d["line1"])}</text>',
            f'  <text x="{cx + 76}" y="{cy + 81}" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="13">{esc(d["line2"])}</text>',
        ])

    parts.extend([
        "",
        "  <!-- Currently Exploring R&D Radar Dock -->",
        f'  <polygon points="{_chamfer_rect(32, 624, 1136, 48, 9)}" fill="url(#exp-card)" stroke="{t["border"]}" stroke-width="1.2" />',
        f'  <rect x="32" y="635" width="4" height="26" fill="{t["accent"]}" />',
        f'  <text x="52" y="652" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="12" font-weight="700" letter-spacing="1.0">EXPLORING</text>',
    ])

    px = 156
    for i, (label, pw) in enumerate(_EXPLORING):
        p_color = palette[i % 4]
        parts.extend([
            f'  <rect x="{px}" y="633" width="{pw}" height="30" rx="6" fill="{t["surface_elevated"]}" stroke="{t["border"]}" stroke-width="0.95" />',
            f'  <circle cx="{px + 13}" cy="648" r="2.8" fill="{p_color}"><animate attributeName="opacity" values="0.3;1;0.3" dur="2.2s" begin="{i * 0.45:.2f}s" repeatCount="indefinite" /></circle>',
            f'  <text x="{px + 24}" y="652.5" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="12.5" font-weight="600">{esc(label)}</text>',
        ])
        px += pw + 12

    parts.extend([
        f'  <circle cx="1074" cy="648" r="3.2" fill="{t["accent"]}"><animate attributeName="opacity" values="0.3;1;0.3" dur="1.8s" repeatCount="indefinite" /></circle>',
        f'  <text x="1148" y="652" text-anchor="end" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="0.8">R&amp;D LIVE</text>',
        "</svg>",
    ])
    return "\n".join(parts) + "\n"
