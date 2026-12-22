"""Generator for assets/generated/connect-{theme}.svg and clickable HUD buttons."""

from __future__ import annotations

from typing import Any

from svg_utils import FONT_MONO, FONT_SANS, esc, svg_open


def _chamfer_rect(x: int, y: int, w: int, h: int, ch: int) -> str:
    """Return polygon points string for a chamfered rectangle."""
    return (
        f"{x + ch},{y} {x + w - ch},{y} {x + w},{y + ch} "
        f"{x + w},{y + h - ch} {x + w - ch},{y + h} {x + ch},{y + h} "
        f"{x},{y + h - ch} {x},{y + ch}"
    )


def render_connect(profile: dict[str, Any], theme: dict[str, Any]) -> str:
    """Render an upgraded 1200x216 sci-fi HUD Connect console with rotating JR monogram."""
    w, h = 1200, 216
    t = theme
    is_light = t.get("name") == "light"
    well_fill = "#E2E8F0" if is_light else "#0B1626"
    card_bot = "#F8FAFC" if is_light else "#0B1625"
    success = t.get("success", "#34D399")

    parts = [
        svg_open(
            w,
            h,
            f"Connect with {profile['name']}",
            "Developer Universe contact console with rotating JR monogram and live signal equalizer.",
        ),
        "  <defs>",
        f'    <linearGradient id="con-bg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="{t["bg"]}" /><stop offset="100%" stop-color="{t["surface"]}" /></linearGradient>',
        f'    <linearGradient id="con-card" x1="0%" y1="0%" x2="0%" y2="100%"><stop offset="0%" stop-color="{t["surface"]}" stop-opacity="{"0.98" if is_light else "0.94"}" /><stop offset="100%" stop-color="{card_bot}" stop-opacity="0.98" /></linearGradient>',
        f'    <radialGradient id="con-glow" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="{t["accent"]}" stop-opacity="{"0.10" if is_light else "0.18"}" /><stop offset="100%" stop-color="{t["bg"]}" stop-opacity="0" /></radialGradient>',
        f'    <pattern id="con-grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M 40 0 L 0 0 0 40" fill="none" stroke="{t["grid"]}" stroke-width="0.9" stroke-opacity="{"0.45" if is_light else "0.38"}" /></pattern>',
        "  </defs>",
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#con-bg)" stroke="{t["border"]}" stroke-width="1.5" />',
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#con-grid)" />',
        '  <ellipse cx="1016" cy="108" rx="220" ry="120" fill="url(#con-glow)"><animate attributeName="opacity" values="0.6;1;0.6" dur="5s" repeatCount="indefinite" /></ellipse>',
        f'  <path d="M 18 44 V 18 H 44" fill="none" stroke="{t["accent"]}" stroke-width="2" stroke-linecap="round" opacity="0.78" />',
        f'  <path d="M {w - 44} 18 H {w - 18} V 44" fill="none" stroke="{t["accent"]}" stroke-width="2" stroke-linecap="round" opacity="0.78" />',
        f'  <path d="M 18 {h - 44} V {h - 18} H 44" fill="none" stroke="{t["secondary"]}" stroke-width="2" stroke-linecap="round" opacity="0.78" />',
        f'  <path d="M {w - 44} {h - 18} H {w - 18} V {h - 44}" fill="none" stroke="{t["secondary"]}" stroke-width="2" stroke-linecap="round" opacity="0.78" />',
        "",
        "  <!-- Left Rotating Orbital JR Monogram -->",
        f'  <circle cx="86" cy="108" r="42" fill="none" stroke="{t["accent"]}" stroke-width="1.4" stroke-dasharray="8 6" opacity="0.75">',
        '    <animateTransform attributeName="transform" type="rotate" from="0 86 108" to="360 86 108" dur="24s" repeatCount="indefinite" />',
        "  </circle>",
        f'  <circle cx="86" cy="108" r="34" fill="{t["surface_elevated"]}" stroke="{t["border"]}" stroke-width="1.5" />',
        f'  <text x="86" y="116" text-anchor="middle" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="24" font-weight="800" letter-spacing="1.0">{esc(profile.get("monogram", "JR"))}</text>',
        "",
        "  <!-- Center Mission Block -->",
        f'  <text x="152" y="64" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="12" font-weight="700" letter-spacing="1.3">TRANSMISSION OPEN · @{esc(profile["username"])} · {esc(profile["location"].upper())}</text>',
        f'  <text x="152" y="99" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="23.5" font-weight="700">Building software with purpose, precision and curiosity.</text>',
        f'  <text x="152" y="127" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="13.5">Software Engineering · Frontend Architecture · Automation · Systems Integration</text>',
    ]

    chips = (
        ("COLOMBIA · UTC-5", 140, t["accent"]),
        ("OPEN TO COLLABORATION", 186, t["secondary"]),
        ("ZERO-JS SVG UNIVERSE", 172, success),
    )
    cx = 152
    for idx, (label, cw, color) in enumerate(chips):
        parts.extend([
            f'  <rect x="{cx}" y="146" width="{cw}" height="24" rx="5" fill="{t["surface_elevated"]}" stroke="{t["border"]}" stroke-width="0.95" />',
            f'  <circle cx="{cx + 12}" cy="158" r="2.5" fill="{color}"><animate attributeName="opacity" values="0.35;1;0.35" dur="2.2s" begin="{idx * 0.4:.1f}s" repeatCount="indefinite" /></circle>',
            f'  <text x="{cx + 22}" y="162" fill="{t["text_primary"]}" font-family="{FONT_MONO}" font-size="10.2" font-weight="600" letter-spacing="0.4">{label}</text>',
        ])
        cx += cw + 10

    parts.extend([
        "",
        "  <!-- Right Channels Online Console -->",
        f'  <polygon points="{_chamfer_rect(868, 38, 296, 140, 12)}" fill="url(#con-card)" stroke="{t["border"]}" stroke-width="1.3" />',
        f'  <line x1="888" y1="38" x2="1144" y2="38" stroke="{t["accent"]}" stroke-width="1.4" opacity="0.35" />',
        f'  <rect x="888" y="36.5" width="54" height="3" rx="1.5" fill="{t["accent"]}"><animate attributeName="x" values="888;1090;888" dur="4.8s" repeatCount="indefinite" /></rect>',
        f'  <circle cx="894" cy="64" r="4" fill="{t["accent"]}"><animate attributeName="opacity" values="0.3;1;0.3" dur="1.8s" repeatCount="indefinite" /></circle>',
        f'  <text x="908" y="68.5" fill="{t["text_primary"]}" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" letter-spacing="0.6">CHANNELS ONLINE</text>',
        f'  <rect x="888" y="79" width="256" height="50" rx="8" fill="{well_fill}" stroke="{t["border"]}" stroke-width="0.9" />',
    ])

    eq_colors = (t["primary"], t["secondary"], t["accent"], success, t["accent"], t["secondary"], t["primary"])
    eq_specs = (
        ("1.7s", "0.0s", "10;28;16;22;10", "112;94;106;100;112"),
        ("2.0s", "0.2s", "26;12;32;18;26", "96;110;90;104;96"),
        ("1.5s", "0.4s", "16;34;12;26;16", "106;88;110;96;106"),
        ("2.2s", "0.1s", "34;18;36;22;34", "88;104;86;100;88"),
        ("1.6s", "0.3s", "14;32;16;28;14", "108;90;106;94;108"),
        ("2.1s", "0.5s", "24;10;28;16;24", "98;112;94;106;98"),
        ("1.8s", "0.2s", "12;24;10;20;12", "110;98;112;102;110"),
    )
    for i, (dur, begin, vals, y_vals) in enumerate(eq_specs):
        bx = 937 + i * 24
        parts.append(
            f'  <rect x="{bx}" y="98" width="14" height="24" rx="3" fill="{eq_colors[i]}">'
            f'<animate attributeName="height" values="{vals}" dur="{dur}" begin="{begin}" repeatCount="indefinite" />'
            f'<animate attributeName="y" values="{y_vals}" dur="{dur}" begin="{begin}" repeatCount="indefinite" /></rect>'
        )

    parts.extend([
        f'  <text x="1004" y="156" text-anchor="middle" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" letter-spacing="0.6">SELECT A CHANNEL BELOW</text>',
        f'  <path d="M 1106 149 L 1112 155 L 1118 149" fill="none" stroke="{t["accent"]}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><animateTransform attributeName="transform" type="translate" values="0 -2;0 3;0 -2" dur="1.6s" repeatCount="indefinite" /></path>',
        "</svg>",
    ])
    return "\n".join(parts) + "\n"


def render_connect_button(label: str, icon_type: str, theme: dict[str, Any]) -> str:
    """Render an individual clickable 264x56 chamfered animated HUD button SVG."""
    w, h = 264, 56
    t = theme
    is_light = t.get("name") == "light"
    well_fill = "#E2E8F0" if is_light else "#0B1626"
    accent = t["secondary"] if icon_type == "linkedin" else t["accent"]

    if icon_type == "github":
        sub = "@jhormanrios0"
        icon = (
            f'<circle cx="10" cy="10" r="8" fill="none" stroke="{accent}" stroke-width="1.5" />'
            f'<circle cx="7" cy="7.5" r="1.7" fill="{accent}" />'
            f'<circle cx="13" cy="7.5" r="1.7" fill="{accent}" />'
            f'<circle cx="10" cy="13.5" r="1.7" fill="{accent}" />'
            f'<path d="M7 9.2 V10.6 Q7 12.2 8.6 12.8 M13 9.2 V10.6 Q13 12.2 11.4 12.8" '
            f'fill="none" stroke="{accent}" stroke-width="1.3" />'
        )
    elif icon_type == "repos":
        sub = "Public Projects"
        icon = (
            f'<rect x="3" y="2.5" width="14" height="15" rx="2.5" fill="none" stroke="{accent}" stroke-width="1.5" />'
            f'<line x1="6.5" y1="7" x2="13.5" y2="7" stroke="{accent}" stroke-width="1.4" stroke-linecap="round" />'
            f'<line x1="6.5" y1="10.5" x2="13.5" y2="10.5" stroke="{accent}" stroke-width="1.4" stroke-linecap="round" />'
            f'<line x1="6.5" y1="14" x2="10.5" y2="14" stroke="{accent}" stroke-width="1.4" stroke-linecap="round" />'
        )
    else:
        sub = "Jhorman Rios"
        icon = (
            f'<rect x="2" y="2" width="16" height="16" rx="3" fill="none" stroke="{accent}" stroke-width="1.5" />'
            f'<text x="10" y="14" text-anchor="middle" fill="{accent}" font-family="{FONT_SANS}" font-size="11" font-weight="800">in</text>'
        )

    parts = [
        svg_open(w, h, label, f"Clickable {label} HUD button."),
        "  <defs>",
        f'    <linearGradient id="btn-bg" x1="0%" y1="0%" x2="0%" y2="100%"><stop offset="0%" stop-color="{t["surface_elevated"]}" /><stop offset="100%" stop-color="{t["surface"]}" /></linearGradient>',
        "  </defs>",
        f'  <polygon points="{_chamfer_rect(2, 2, w - 4, h - 4, 10)}" fill="url(#btn-bg)" stroke="{t["border"]}" stroke-width="1.4" />',
        f'  <rect x="22" y="1" width="46" height="2.6" rx="1.3" fill="{accent}"><animate attributeName="x" values="22;196;22" dur="3.6s" repeatCount="indefinite" /></rect>',
        f'  <line x1="164" y1="54" x2="240" y2="54" stroke="{accent}" stroke-width="2" opacity="0.65" />',
        f'  <rect x="12" y="10" width="36" height="36" rx="8" fill="{well_fill}" stroke="{accent}" stroke-width="1" stroke-opacity="0.6" />',
        f'  <g transform="translate(20, 18)">{icon}</g>',
        f'  <text x="60" y="27" fill="{t["text_primary"]}" font-family="{FONT_MONO}" font-size="14.5" font-weight="700">{esc(label)}</text>',
        f'  <text x="60" y="42" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="9.5">{esc(sub)}</text>',
        f'  <text x="242" y="33" text-anchor="end" fill="{accent}" font-family="{FONT_MONO}" font-size="15" font-weight="700">→<animateTransform attributeName="transform" type="translate" values="0 0;3 0;0 0" dur="1.8s" repeatCount="indefinite" /></text>',
        "</svg>",
    ]
    return "\n".join(parts) + "\n"
