"""Generator for assets/generated/engineering-ecosystem-{theme}.svg.

Renders large-format 2x3 sci-fi HUD technology districts with bespoke vector icons,
an animated crossbar PCB network (vertical spine + dual horizontal highways),
gliding top-rail scanner beams, live 3-bar equalizer meters, and a chamfered
complementary chips bar.
"""

from __future__ import annotations

from typing import Any

from svg_utils import FONT_MONO, FONT_SANS, esc, svg_open


def _tech_icon(name: str, fallback_color: str) -> str:
    """Return a crisp 16x16 inline SVG glyph group for a technology."""
    key = name.lower()

    if key == "javascript":
        return (
            '<rect x="0" y="0" width="16" height="16" rx="3" fill="#F7DF1E" />'
            '<text x="8" y="12" text-anchor="middle" fill="#0F172A" font-family="ui-monospace, monospace" font-size="9" font-weight="800">JS</text>'
        )
    if key == "typescript":
        return (
            '<rect x="0" y="0" width="16" height="16" rx="3" fill="#3178C6" />'
            '<text x="8" y="12" text-anchor="middle" fill="#FFFFFF" font-family="ui-monospace, monospace" font-size="9" font-weight="800">TS</text>'
        )
    if key == "vue.js":
        return (
            '<polygon points="1,2 8,14 15,2 12,2 8,9 4,2" fill="#41B883" />'
            '<polygon points="4.5,2 8,8 11.5,2 9.5,2 8,4.6 6.5,2" fill="#35495E" />'
        )
    if key == "react":
        return (
            '<circle cx="8" cy="8" r="1.8" fill="#61DAFB" />'
            '<ellipse cx="8" cy="8" rx="6.8" ry="2.6" fill="none" stroke="#61DAFB" stroke-width="1.1" />'
            '<ellipse cx="8" cy="8" rx="6.8" ry="2.6" fill="none" stroke="#61DAFB" stroke-width="1.1" transform="rotate(60 8 8)" />'
            '<ellipse cx="8" cy="8" rx="6.8" ry="2.6" fill="none" stroke="#61DAFB" stroke-width="1.1" transform="rotate(120 8 8)" />'
        )
    if key == "astro":
        return (
            '<path d="M8 1.5 L13 13.5 L10.2 13.5 L8 8 L5.8 13.5 L3 13.5 Z" fill="#FF5D01" />'
            '<circle cx="8" cy="13.5" r="1.6" fill="#FF5D01" />'
        )
    if "html5" in key or "css3" in key:
        return (
            '<polygon points="2,1 14,1 13,13 8,15 3,13" fill="#E34F26" />'
            '<path d="M5 4.5 H11 L10.7 6.5 H6.8 L7 8.5 H10.5 L10 11.5 L8 12.2 L6 11.5 L5.8 9.8" fill="none" stroke="#FFFFFF" stroke-width="1.2" />'
        )
    if key == "seo":
        return (
            '<circle cx="7" cy="7" r="4.5" fill="none" stroke="#22D3EE" stroke-width="1.5" />'
            '<line x1="10.5" y1="10.5" x2="14" y2="14" stroke="#22D3EE" stroke-width="1.6" stroke-linecap="round" />'
            '<circle cx="7" cy="7" r="1.4" fill="#38BDF8" />'
        )
    if key == "data analysis":
        return (
            '<rect x="2" y="9" width="2.8" height="5" rx="0.8" fill="#38BDF8" />'
            '<rect x="6.6" y="5.5" width="2.8" height="8.5" rx="0.8" fill="#22D3EE" />'
            '<rect x="11.2" y="2.5" width="2.8" height="11.5" rx="0.8" fill="#3B82F6" />'
        )
    if key == "apps script":
        return (
            '<path d="M4 3 L12 8 L4 13 Z" fill="#4285F4" />'
            '<circle cx="12" cy="8" r="2.2" fill="#34A853" />'
        )
    if key == "browser audits":
        return (
            '<rect x="1.5" y="2.5" width="13" height="10.5" rx="2" fill="none" stroke="#38BDF8" stroke-width="1.3" />'
            '<line x1="1.5" y1="5.5" x2="14.5" y2="5.5" stroke="#38BDF8" stroke-width="1.1" />'
            '<circle cx="7.4" cy="9.2" r="2" fill="none" stroke="#22D3EE" stroke-width="1.2" />'
            '<line x1="8.9" y1="10.7" x2="10.8" y2="12.5" stroke="#22D3EE" stroke-width="1.2" stroke-linecap="round" />'
        )
    if key == "auto backups":
        return (
            '<path d="M12.6 6.8 A4.8 4.8 0 0 0 4.2 5.2" fill="none" stroke="#34D399" stroke-width="1.4" stroke-linecap="round" />'
            '<polygon points="13.8,4.6 13,7.7 10,6.6" fill="#34D399" />'
            '<path d="M3.4 9.2 A4.8 4.8 0 0 0 11.8 10.8" fill="none" stroke="#22D3EE" stroke-width="1.4" stroke-linecap="round" />'
            '<polygon points="2.2,11.4 3,8.3 6,9.4" fill="#22D3EE" />'
            '<rect x="6.4" y="6.6" width="3.2" height="2.8" rx="0.6" fill="#38BDF8" />'
        )
    if key == "postgresql" or key == "sql":
        return (
            '<ellipse cx="8" cy="4" rx="5.5" ry="2.2" fill="none" stroke="#38BDF8" stroke-width="1.3" />'
            '<path d="M2.5 4 V12 C2.5 13.2 5 14.2 8 14.2 C11 14.2 13.5 13.2 13.5 12 V4" fill="none" stroke="#38BDF8" stroke-width="1.3" />'
            '<path d="M2.5 8 C2.5 9.2 5 10.2 8 10.2 C11 10.2 13.5 9.2 13.5 8" fill="none" stroke="#22D3EE" stroke-width="1.1" />'
        )
    if key == ".net":
        return (
            '<rect x="0.5" y="2" width="15" height="12" rx="3" fill="#512BD4" />'
            '<text x="8" y="10.5" text-anchor="middle" fill="#FFFFFF" font-family="ui-monospace, monospace" font-size="6.8" font-weight="800">.NET</text>'
        )
    if key == "iis" or key == "virtual machines":
        return (
            '<rect x="2" y="2.5" width="12" height="4.5" rx="1.2" fill="none" stroke="#38BDF8" stroke-width="1.3" />'
            '<rect x="2" y="9" width="12" height="4.5" rx="1.2" fill="none" stroke="#22D3EE" stroke-width="1.3" />'
            '<circle cx="4.5" cy="4.7" r="0.9" fill="#38BDF8" />'
            '<circle cx="4.5" cy="11.2" r="0.9" fill="#22D3EE" />'
            '<line x1="7.5" y1="4.7" x2="11.8" y2="4.7" stroke="#38BDF8" stroke-width="1" stroke-linecap="round" />'
            '<line x1="7.5" y1="11.2" x2="11.8" y2="11.2" stroke="#22D3EE" stroke-width="1" stroke-linecap="round" />'
        )
    if key == "tailwind css":
        return (
            '<path d="M2 7 C3.5 4.5 6 4.5 8 6.5 C10 8.5 12 8.5 14 6.5 C12.5 9 10 9 8 7 C6 5 4 5 2 7 Z" fill="#38BDF8" />'
            '<path d="M2 11 C3.5 8.5 6 8.5 8 10.5 C10 12.5 12 12.5 14 10.5 C12.5 13 10 13 8 11 C6 9 4 9 2 11 Z" fill="#38BDF8" />'
        )
    if key == "powershell":
        return (
            '<rect x="1" y="2" width="14" height="12" rx="2.5" fill="#2563EB" />'
            '<path d="M4.5 6 L7.5 8.5 L4.5 11 M8.5 11 H11.5" fill="none" stroke="#FFFFFF" stroke-width="1.4" stroke-linecap="round" />'
        )
    if key == "python":
        return (
            '<path d="M8 1.5 C5 1.5 5 3.5 5 5.5 H9 V6.5 H4 C2.5 6.5 2 8 2 9.5 C2 11 2.5 12.5 4 12.5 H5.5 V10.5 C5.5 9 6.5 8 8 8 H10.5 C11.8 8 12.5 7 12.5 5.5 V3.5 C12.5 2 11 1.5 8 1.5 Z" fill="#3776AB" />'
            '<path d="M8 14.5 C11 14.5 11 12.5 11 10.5 H7 V9.5 H12 C13.5 9.5 14 8 14 6.5 C14 5 13.5 3.5 12 3.5 H10.5 V5.5 C10.5 7 9.5 8 8 8 H5.5 C4.2 8 3.5 9 3.5 10.5 V12.5 C3.5 14 5 14.5 8 14.5 Z" fill="#FFD43B" opacity="0.92" />'
        )
    if "sharepoint" in key:
        return (
            '<circle cx="6.5" cy="6.5" r="4.5" fill="#038387" />'
            '<circle cx="10.5" cy="10" r="3.8" fill="#37C6D0" />'
            '<rect x="1.5" y="4.5" width="7" height="7" rx="1.2" fill="#005A5E" />'
            '<text x="5" y="10" text-anchor="middle" fill="#FFFFFF" font-family="system-ui, sans-serif" font-size="6.5" font-weight="700">S</text>'
        )
    if key == "microsoft 365":
        return (
            '<polygon points="2,3.4 7.4,2.6 7.4,7.5 2,7.5" fill="#00A4EF" />'
            '<polygon points="8.6,2.4 14,1.6 14,7.5 8.6,7.5" fill="#7FBA00" />'
            '<polygon points="2,8.5 7.4,8.5 7.4,13.4 2,12.6" fill="#F25022" />'
            '<polygon points="8.6,8.5 14,8.5 14,14.4 8.6,13.6" fill="#FFB900" />'
        )
    if "rest" in key or "json" in key or "http" in key:
        return (
            '<circle cx="3.5" cy="8" r="2" fill="#38BDF8" />'
            '<circle cx="12.5" cy="4" r="2" fill="#22D3EE" />'
            '<circle cx="12.5" cy="12" r="2" fill="#22D3EE" />'
            '<path d="M5.3 7.2 L10.7 4.8 M5.3 8.8 L10.7 11.2" stroke="#38BDF8" stroke-width="1.3" />'
        )
    if "websocket" in key:
        return (
            '<path d="M3 5 H12 L9.5 2.5 M13 11 H4 L6.5 13.5" fill="none" stroke="#22D3EE" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" />'
        )
    if key == "hono":
        return (
            '<path d="M8.5 1.8 C9.2 4.4 12.2 6.2 12.2 9.4 C12.2 12 10.3 14.2 8 14.2 C5.7 14.2 3.8 12.2 3.8 9.6 C3.8 7.8 4.8 6.4 5.9 5.5 C5.7 7 6.5 7.6 7 7.6 C7 5.2 7.5 3.3 8.5 1.8 Z" fill="#FF5C00" />'
        )
    if "cloudflare" in key:
        return (
            '<path d="M4.5 12 H12.5 C13.8 12 14.5 11 14.5 9.8 C14.5 8.6 13.6 7.8 12.4 7.7 C12 5.7 10.3 4.5 8.3 4.5 C6.2 4.5 4.6 5.9 4.3 7.8 C3 8 2 9 2 10.2 C2 11.3 3 12 4.5 12 Z" fill="#F38020" />'
        )
    if "supabase" in key:
        return '<polygon points="9,1.5 3,9 8,9 7,14.5 13,7 8,7" fill="#3ECF8E" />'
    if key == "git":
        return (
            '<rect x="3" y="3" width="10" height="10" rx="2" transform="rotate(45 8 8)" fill="#F05032" />'
            '<circle cx="8" cy="5.5" r="1.2" fill="#FFFFFF" />'
            '<circle cx="8" cy="10.5" r="1.2" fill="#FFFFFF" />'
            '<line x1="8" y1="6.7" x2="8" y2="9.3" stroke="#FFFFFF" stroke-width="1.2" />'
        )
    if key == "github":
        return (
            '<circle cx="8" cy="8" r="6.4" fill="none" stroke="#94A3B8" stroke-width="1.3" />'
            '<circle cx="5.4" cy="5.8" r="1.4" fill="#22D3EE" />'
            '<circle cx="10.6" cy="5.8" r="1.4" fill="#22D3EE" />'
            '<circle cx="8" cy="11" r="1.4" fill="#38BDF8" />'
            '<path d="M5.4 7.2 V8.6 Q5.4 10 6.8 10.4 M10.6 7.2 V8.6 Q10.6 10 9.2 10.4" fill="none" stroke="#38BDF8" stroke-width="1.2" />'
        )
    if key == "github actions":
        return (
            '<circle cx="8" cy="8" r="6.3" fill="none" stroke="#38BDF8" stroke-width="1.4" stroke-dasharray="6 2.5" />'
            '<polygon points="6.6,5.2 11.4,8 6.6,10.8" fill="#22D3EE" />'
        )
    if key == "dependabot":
        return (
            '<path d="M8 1.6 L13.5 3.6 V8 C13.5 11.2 11.1 13.4 8 14.5 C4.9 13.4 2.5 11.2 2.5 8 V3.6 Z" fill="none" stroke="#22D3EE" stroke-width="1.35" />'
            '<path d="M5.4 8.2 L7.2 10 L10.8 6.2" fill="none" stroke="#34D399" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" />'
        )
    if key == "sha pinning":
        return (
            '<rect x="3.2" y="7" width="9.6" height="7" rx="1.6" fill="none" stroke="#38BDF8" stroke-width="1.35" />'
            '<path d="M5.2 7 V5 A2.8 2.8 0 0 1 10.8 5 V7" fill="none" stroke="#22D3EE" stroke-width="1.35" />'
            '<circle cx="8" cy="10.5" r="1.3" fill="#22D3EE" />'
        )
    if key == "docker":
        return (
            '<rect x="2" y="8" width="12" height="4.5" rx="1.5" fill="#2496ED" />'
            '<rect x="4" y="5" width="2.5" height="2.3" fill="#2496ED" />'
            '<rect x="7" y="5" width="2.5" height="2.3" fill="#2496ED" />'
            '<rect x="7" y="2.3" width="2.5" height="2.3" fill="#38BDF8" />'
        )
    if key == "figma":
        return (
            '<circle cx="6" cy="4" r="2" fill="#F24E1E" />'
            '<circle cx="10" cy="4" r="2" fill="#FF7262" />'
            '<circle cx="6" cy="8" r="2" fill="#A259FF" />'
            '<circle cx="10" cy="8" r="2" fill="#1ABCFE" />'
            '<circle cx="6" cy="12" r="2" fill="#0ACF83" />'
        )
    if key == "design systems":
        return (
            '<rect x="2" y="2" width="5.2" height="5.2" rx="1.2" fill="#38BDF8" />'
            '<rect x="8.8" y="2" width="5.2" height="5.2" rx="1.2" fill="none" stroke="#22D3EE" stroke-width="1.3" />'
            '<rect x="2" y="8.8" width="5.2" height="5.2" rx="1.2" fill="none" stroke="#22D3EE" stroke-width="1.3" />'
            '<rect x="8.8" y="8.8" width="5.2" height="5.2" rx="1.2" fill="#2563EB" />'
        )
    if key == "ai agents & mcp":
        return (
            '<circle cx="8" cy="3.6" r="2" fill="#22D3EE" />'
            '<circle cx="3.4" cy="11.8" r="2" fill="#38BDF8" />'
            '<circle cx="12.6" cy="11.8" r="2" fill="#38BDF8" />'
            '<path d="M7 5.3 L4.4 10.1 M9 5.3 L11.6 10.1 M5.4 11.8 H10.6" stroke="#22D3EE" stroke-width="1.2" />'
        )
    if "ai" in key or "prompt" in key:
        return '<path d="M8 1.5 L9.4 6.6 L14.5 8 L9.4 9.4 L8 14.5 L6.6 9.4 L1.5 8 L6.6 6.6 Z" fill="#22D3EE" />'
    if key == "c#":
        return (
            '<rect x="0.5" y="1.5" width="15" height="13" rx="3" fill="#512BD4" />'
            '<text x="8" y="11" text-anchor="middle" fill="#FFFFFF" font-family="ui-monospace, monospace" font-size="8.2" font-weight="800">C#</text>'
        )
    if key == "bash":
        return (
            '<rect x="1" y="2" width="14" height="12" rx="2.5" fill="#1E293B" stroke="#34D399" stroke-width="1.1" />'
            '<path d="M4.2 6 L7 8.4 L4.2 10.8 M8 10.8 H11.4" fill="none" stroke="#34D399" stroke-width="1.35" stroke-linecap="round" />'
        )
    if key == "file processing":
        return (
            '<path d="M4 1.8 H9.5 L12.5 4.8 V14.2 H4 Z" fill="none" stroke="#38BDF8" stroke-width="1.25" stroke-linejoin="round" />'
            '<line x1="5.8" y1="7.5" x2="10.7" y2="7.5" stroke="#22D3EE" stroke-width="1.1" />'
            '<line x1="5.8" y1="10" x2="10.7" y2="10" stroke="#22D3EE" stroke-width="1.1" />'
            '<line x1="5.8" y1="12.2" x2="9" y2="12.2" stroke="#38BDF8" stroke-width="1.1" />'
        )

    return (
        f'<rect x="2" y="2" width="12" height="12" rx="3" fill="none" stroke="{fallback_color}" stroke-width="1.5" />'
        f'<circle cx="8" cy="8" r="2.5" fill="{fallback_color}" />'
    )


def _short_label(name: str) -> str:
    """Keep technical names crisp without awkward ellipsis truncation."""
    aliases = {
        "Microsoft SharePoint": "SharePoint",
        "SharePoint REST API": "SharePoint REST",
        "Institutional Portals": "Gov Portals",
        "Cloudflare Workers": "CF Workers",
        "Automated Backups": "Auto Backups",
    }
    return aliases.get(name, name)


def render_ecosystem(tech_config: dict[str, Any], theme: dict[str, Any]) -> str:
    """Render large-format 1200x1190 2x3 Engineering Ecosystem HUD with bespoke icons and crossbar PCB bus."""
    w, h = 1200, 1190
    t = theme
    is_light = t.get("name") == "light"
    districts = tech_config["districts"]
    complementary = tech_config.get("complementary", [])
    total_caps = sum(len(d.get("items", [])) for d in districts)

    well_fill = "#E2E8F0" if is_light else "#0B1626"
    card_bot = "#F8FAFC" if is_light else "#0B1625"

    parts = [
        svg_open(
            w,
            h,
            "Engineering Ecosystem — Technology Architecture",
            "Large-format 2x3 sci-fi HUD technology districts with bespoke vector icons, animated crossbar PCB network, scanner beams, and live telemetry meters.",
        ),
        "  <defs>",
        '    <linearGradient id="eco-bg" x1="0%" y1="0%" x2="100%" y2="100%">',
        f'      <stop offset="0%" stop-color="{t["bg"]}" />',
        f'      <stop offset="100%" stop-color="{t["surface"]}" />',
        "    </linearGradient>",
        '    <linearGradient id="card-bg" x1="0%" y1="0%" x2="0%" y2="100%">',
        f'      <stop offset="0%" stop-color="{t["surface"]}" stop-opacity="{"0.98" if is_light else "0.94"}" />',
        f'      <stop offset="100%" stop-color="{card_bot}" stop-opacity="0.98" />',
        "    </linearGradient>",
        '    <radialGradient id="eco-glow" cx="50%" cy="50%" r="50%">',
        f'      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="{"0.10" if is_light else "0.16"}" />',
        f'      <stop offset="68%" stop-color="{t["primary"]}" stop-opacity="0.04" />',
        f'      <stop offset="100%" stop-color="{t["bg"]}" stop-opacity="0" />',
        "    </radialGradient>",
        '    <linearGradient id="packet-lr" x1="0%" y1="0%" x2="100%" y2="0%">',
        f'      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0" />',
        f'      <stop offset="100%" stop-color="{t["accent"]}" stop-opacity="1" />',
        "    </linearGradient>",
        '    <linearGradient id="packet-rl" x1="100%" y1="0%" x2="0%" y2="0%">',
        f'      <stop offset="0%" stop-color="{t["secondary"]}" stop-opacity="0" />',
        f'      <stop offset="100%" stop-color="{t["secondary"]}" stop-opacity="1" />',
        "    </linearGradient>",
        '    <linearGradient id="packet-tb" x1="0%" y1="0%" x2="0%" y2="100%">',
        f'      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0" />',
        f'      <stop offset="100%" stop-color="{t["accent"]}" stop-opacity="1" />',
        "    </linearGradient>",
        '    <linearGradient id="packet-bt" x1="0%" y1="100%" x2="0%" y2="0%">',
        f'      <stop offset="0%" stop-color="{t["secondary"]}" stop-opacity="0" />',
        f'      <stop offset="100%" stop-color="{t["secondary"]}" stop-opacity="1" />',
        "    </linearGradient>",
        '    <pattern id="eco-grid" width="40" height="40" patternUnits="userSpaceOnUse">',
        f'      <path d="M 40 0 L 0 0 0 40" fill="none" stroke="{t["grid"]}" stroke-width="0.9" stroke-opacity="{"0.45" if is_light else "0.38"}" />',
        "    </pattern>",
        "  </defs>",
        "",
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#eco-bg)" stroke="{t["border"]}" stroke-width="1.5" />',
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#eco-grid)" />',
        '  <ellipse cx="600" cy="595" rx="540" ry="440" fill="url(#eco-glow)">',
        '    <animate attributeName="opacity" values="0.65;1;0.65" dur="6s" repeatCount="indefinite" />',
        "  </ellipse>",
        "",
        "  <!-- Unified 4-Corner HUD Brackets -->",
        f'  <path d="M 18 44 V 18 H 44" fill="none" stroke="{t["accent"]}" stroke-width="2" stroke-linecap="round" opacity="0.78" />',
        f'  <path d="M {w - 44} 18 H {w - 18} V 44" fill="none" stroke="{t["accent"]}" stroke-width="2" stroke-linecap="round" opacity="0.78" />',
        f'  <path d="M 18 {h - 44} V {h - 18} H 44" fill="none" stroke="{t["secondary"]}" stroke-width="2" stroke-linecap="round" opacity="0.78" />',
        f'  <path d="M {w - 44} {h - 18} H {w - 18} V {h - 44}" fill="none" stroke="{t["secondary"]}" stroke-width="2" stroke-linecap="round" opacity="0.78" />',
        "",
        "  <!-- Header -->",
        f'  <text x="36" y="38" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="13" font-weight="600" letter-spacing="1.4">TECHNICAL ARCHITECTURE · {len(districts)} CAPABILITY DISTRICTS</text>',
        f'  <text x="36" y="74" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="34" font-weight="700" letter-spacing="-0.5">Engineering Ecosystem</text>',
        f'  <text x="36" y="98" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="16">Core capabilities, enterprise platforms, data &amp; automation tooling organized by domain</text>',
        "",
        "  <!-- Top-Right Live Telemetry Pill -->",
        f'  <rect x="868" y="28" width="300" height="38" rx="9" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.2" />',
        f'  <circle cx="890" cy="47" r="4.2" fill="{t["accent"]}">',
        '    <animate attributeName="opacity" values="0.35;1;0.35" dur="2s" repeatCount="indefinite" />',
        "  </circle>",
        f'  <text x="906" y="51.5" fill="{t["text_primary"]}" font-family="{FONT_MONO}" font-size="13" font-weight="700" letter-spacing="0.4">{len(districts)} DISTRICTS · {total_caps} CAPABILITIES</text>',
        "",
        "  <!-- Central Vertical PCB Spine (x=600, y=148..1044) -->",
        f'  <line x1="600" y1="148" x2="600" y2="1044" stroke="{t["border"]}" stroke-width="2.2" />',
        f'  <line x1="600" y1="148" x2="600" y2="1044" stroke="{t["accent"]}" stroke-width="1.8" stroke-dasharray="14 22" opacity="0.72">',
        '    <animate attributeName="stroke-dashoffset" from="0" to="-72" dur="3.6s" repeatCount="indefinite" />',
        "  </line>",
        "  <!-- Vertical Packet T->B -->",
        "  <g>",
        '    <rect x="-1.6" y="-28" width="3.2" height="28" rx="1.6" fill="url(#packet-tb)" />',
        f'    <circle cx="0" cy="0" r="3.4" fill="{t["accent"]}" />',
        '    <animateTransform attributeName="transform" type="translate" values="600 148;600 1044" dur="5.2s" repeatCount="indefinite" />',
        "  </g>",
        "  <!-- Vertical Packet B->T -->",
        "  <g>",
        '    <rect x="-1.6" y="0" width="3.2" height="28" rx="1.6" fill="url(#packet-bt)" />',
        f'    <circle cx="0" cy="0" r="3.2" fill="{t["secondary"]}" />',
        '    <animateTransform attributeName="transform" type="translate" values="600 1044;600 148" dur="6.0s" repeatCount="indefinite" />',
        "  </g>",
        "",
        "  <!-- Horizontal Highway #1 (y=426) -->",
        f'  <line x1="64" y1="426" x2="1136" y2="426" stroke="{t["border"]}" stroke-width="2.2" />',
        f'  <line x1="64" y1="426" x2="1136" y2="426" stroke="{t["accent"]}" stroke-width="1.8" stroke-dasharray="14 22" opacity="0.72">',
        '    <animate attributeName="stroke-dashoffset" from="0" to="-72" dur="3.6s" repeatCount="indefinite" />',
        "  </line>",
        "  <g>",
        '    <rect x="-28" y="-1.6" width="28" height="3.2" rx="1.6" fill="url(#packet-lr)" />',
        f'    <circle cx="0" cy="0" r="3.4" fill="{t["accent"]}" />',
        '    <animateTransform attributeName="transform" type="translate" values="64 426;1136 426" dur="4.6s" repeatCount="indefinite" />',
        "  </g>",
        "",
        "  <!-- Horizontal Highway #2 (y=758) -->",
        f'  <line x1="64" y1="758" x2="1136" y2="758" stroke="{t["border"]}" stroke-width="2.2" />',
        f'  <line x1="64" y1="758" x2="1136" y2="758" stroke="{t["secondary"]}" stroke-width="1.8" stroke-dasharray="14 22" opacity="0.72">',
        '    <animate attributeName="stroke-dashoffset" from="0" to="-72" dur="3.6s" repeatCount="indefinite" />',
        "  </line>",
        "  <g>",
        '    <rect x="0" y="-1.6" width="28" height="3.2" rx="1.6" fill="url(#packet-rl)" />',
        f'    <circle cx="0" cy="0" r="3.4" fill="{t["secondary"]}" />',
        '    <animateTransform attributeName="transform" type="translate" values="1136 758;64 758" dur="5.4s" repeatCount="indefinite" />',
        "  </g>",
    ]

    for s_idx, sy in enumerate((260, 592, 924)):
        tap_color = t["accent"] if s_idx % 2 == 0 else t["secondary"]
        parts.extend([
            f'  <line x1="582" y1="{sy}" x2="618" y2="{sy}" stroke="{t["border"]}" stroke-width="2" />',
            f'  <line x1="582" y1="{sy}" x2="618" y2="{sy}" stroke="{tap_color}" stroke-width="1.6" opacity="0.7" />',
            f'  <circle cx="600" cy="{sy}" r="3.2" fill="{tap_color}"><animate attributeName="opacity" values="0.25;1;0.25" dur="{2.1 + s_idx * 0.3:.1f}s" begin="{s_idx * 0.4:.1f}s" repeatCount="indefinite" /></circle>',
        ])

    for h_idx, hy in enumerate((426, 758)):
        hub_color = t["accent"] if h_idx == 0 else t["secondary"]
        parts.extend([
            f'  <circle cx="600" cy="{hy}" r="7" fill="none" stroke="{hub_color}" stroke-width="1.6"><animate attributeName="r" values="7;13;7" dur="2.6s" begin="{h_idx * 0.9:.1f}s" repeatCount="indefinite" /><animate attributeName="opacity" values="0.9;0.15;0.9" dur="2.6s" begin="{h_idx * 0.9:.1f}s" repeatCount="indefinite" /></circle>',
            f'  <circle cx="600" cy="{hy}" r="3.2" fill="{hub_color}" />',
        ])

    for j_idx, (jx, jy) in enumerate(((307, 426), (893, 426), (307, 758), (893, 758))):
        j_delay = f"{j_idx * 0.5:.1f}"
        j_color = t["accent"] if j_idx % 2 == 0 else t["secondary"]
        parts.extend([
            f'  <line x1="{jx}" y1="{jy - 18}" x2="{jx}" y2="{jy + 18}" stroke="{t["border"]}" stroke-width="2" />',
            f'  <line x1="{jx}" y1="{jy - 18}" x2="{jx}" y2="{jy + 18}" stroke="{j_color}" stroke-width="1.5" opacity="0.6" />',
            f'  <circle cx="{jx}" cy="{jy - 18}" r="2.6" fill="{j_color}"><animate attributeName="cy" values="{jy - 18};{jy + 18};{jy - 18}" dur="2.8s" begin="{j_delay}s" repeatCount="indefinite" /></circle>',
            f'  <circle cx="{jx}" cy="{jy}" r="5" fill="none" stroke="{j_color}" stroke-width="1.2"><animate attributeName="r" values="4.5;8.5;4.5" dur="2.4s" begin="{j_delay}s" repeatCount="indefinite" /><animate attributeName="opacity" values="0.85;0.15;0.85" dur="2.4s" begin="{j_delay}s" repeatCount="indefinite" /></circle>',
            f'  <circle cx="{jx}" cy="{jy}" r="2.4" fill="{j_color}" />',
        ])

    col_w, row_h, gap_x, gap_y = 550, 296, 36, 36
    start_x, start_y = 32, 112
    district_accents = [t["accent"], t["secondary"], t["primary"], t["secondary"], t["accent"], t["primary"]]

    for idx, dist in enumerate(districts[:6]):
        col = idx % 2
        row = idx // 2
        cx = start_x + col * (col_w + gap_x)
        cy = start_y + row * (row_h + gap_y)
        accent = district_accents[idx]
        ch = 12
        card_pts = (
            f"{cx + ch},{cy} {cx + col_w - ch},{cy} {cx + col_w},{cy + ch} "
            f"{cx + col_w},{cy + row_h - ch} {cx + col_w - ch},{cy + row_h} {cx + ch},{cy + row_h} "
            f"{cx},{cy + row_h - ch} {cx},{cy + ch}"
        )
        pulse_delay = f"{idx * 1.2:.1f}"
        scan_dur = f"{5.2 + (idx % 3) * 0.6:.1f}"
        num_str = f"{idx + 1:02d}"

        parts.extend([
            "",
            f'  <!-- District {num_str}: {esc(dist["title"])} -->',
            f'  <polygon points="{card_pts}" fill="url(#card-bg)" stroke="{t["border"]}" stroke-width="1.4">',
            f'    <animate attributeName="stroke" values="{t["border"]};{accent};{t["border"]};{t["border"]}" keyTimes="0;0.16;0.34;1" dur="7.2s" begin="{pulse_delay}s" repeatCount="indefinite" />',
            "  </polygon>",
            f'  <line x1="{cx + 22}" y1="{cy}" x2="{cx + col_w - 22}" y2="{cy}" stroke="{accent}" stroke-width="1.5" opacity="0.35" />',
            f'  <rect x="{cx + 22}" y="{cy - 1.5:.1f}" width="84" height="3" rx="1.5" fill="{accent}">',
            f'    <animate attributeName="x" values="{cx + 22};{cx + col_w - 106};{cx + 22}" dur="{scan_dur}s" begin="{idx * 0.4:.1f}s" repeatCount="indefinite" />',
            "  </rect>",
            "  <!-- Index Pill -->",
            f'  <rect x="{cx + 20}" y="{cy + 16}" width="34" height="24" rx="5" fill="{well_fill}" stroke="{accent}" stroke-width="1" stroke-opacity="0.72" />',
            f'  <text x="{cx + 37}" y="{cy + 32.5:.1f}" text-anchor="middle" fill="{accent}" font-family="{FONT_MONO}" font-size="13" font-weight="700">{num_str}</text>',
            f'  <text x="{cx + 64}" y="{cy + 34}" fill="{accent}" font-family="{FONT_MONO}" font-size="16.5" font-weight="700" letter-spacing="1.0">{esc(dist["title"].upper())}</text>',
            "  <!-- Live 3-Bar Equalizer -->",
            f'  <rect x="{cx + 486}" y="{cy + 24}" width="5" height="12" rx="1.4" fill="{accent}"><animate attributeName="height" values="5;16;8;13;5" dur="1.7s" begin="{idx * 0.2:.1f}s" repeatCount="indefinite" /><animate attributeName="y" values="{cy + 31};{cy + 20};{cy + 28};{cy + 23};{cy + 31}" dur="1.7s" begin="{idx * 0.2:.1f}s" repeatCount="indefinite" /></rect>',
            f'  <rect x="{cx + 494}" y="{cy + 21}" width="5" height="15" rx="1.4" fill="{accent}"><animate attributeName="height" values="14;6;16;9;14" dur="2.1s" begin="{idx * 0.3:.1f}s" repeatCount="indefinite" /><animate attributeName="y" values="{cy + 22};{cy + 30};{cy + 20};{cy + 27};{cy + 22}" dur="2.1s" begin="{idx * 0.3:.1f}s" repeatCount="indefinite" /></rect>',
            f'  <rect x="{cx + 502}" y="{cy + 25}" width="5" height="11" rx="1.4" fill="{accent}"><animate attributeName="height" values="7;15;5;16;7" dur="1.9s" begin="{idx * 0.15:.2f}s" repeatCount="indefinite" /><animate attributeName="y" values="{cy + 29};{cy + 21};{cy + 31};{cy + 20};{cy + 29}" dur="1.9s" begin="{idx * 0.15:.2f}s" repeatCount="indefinite" /></rect>',
            "  <!-- Pulsing Radar LED -->",
            f'  <circle cx="{cx + 524}" cy="{cy + 28}" r="5.5" fill="none" stroke="{accent}" stroke-width="1.2"><animate attributeName="r" values="4.5;9;4.5" dur="2.4s" begin="{pulse_delay}s" repeatCount="indefinite" /><animate attributeName="opacity" values="0.85;0.12;0.85" dur="2.4s" begin="{pulse_delay}s" repeatCount="indefinite" /></circle>',
            f'  <circle cx="{cx + 524}" cy="{cy + 28}" r="3" fill="{accent}" />',
            f'  <line x1="{cx + 20}" y1="{cy + 56}" x2="{cx + col_w - 20}" y2="{cy + 56}" stroke="{t["border"]}" stroke-width="1.1" />',
        ])

        tile_w, tile_h = 248, 46
        for t_idx, item in enumerate(dist["items"][:8]):
            t_col = t_idx % 2
            t_row = t_idx // 2
            tx = cx + 20 + t_col * (tile_w + 14)
            ty = cy + 68 + t_row * (tile_h + 10)
            icon_svg = _tech_icon(item, accent)
            label = _short_label(item)
            dot_delay = f"{(idx * 0.4) + (t_idx * 0.25):.2f}"

            parts.extend([
                f'  <rect x="{tx}" y="{ty}" width="{tile_w}" height="{tile_h}" rx="8" fill="{t["surface_elevated"]}" stroke="{t["border"]}" stroke-width="1" />',
                f'  <rect x="{tx + 6}" y="{ty + 6}" width="34" height="34" rx="7" fill="{well_fill}" stroke="{t["border"]}" stroke-width="0.8" />',
                f'  <g transform="translate({tx + 11}, {ty + 11}) scale(1.5)">{icon_svg}</g>',
                f'  <text x="{tx + 50}" y="{ty + 28.5:.1f}" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="16" font-weight="600">{esc(label)}</text>',
                f'  <circle cx="{tx + 234}" cy="{ty + 23}" r="2.2" fill="{accent}" opacity="0.5"><animate attributeName="opacity" values="0.22;0.9;0.22" dur="2.8s" begin="{dot_delay}s" repeatCount="indefinite" /></circle>',
            ])

    # Upgraded Chamfered Complementary Footer Bar
    fx, fy, fw, fh, fch = 32, 1096, 1136, 68, 10
    foot_pts = (
        f"{fx + fch},{fy} {fx + fw - fch},{fy} {fx + fw},{fy + fch} "
        f"{fx + fw},{fy + fh - fch} {fx + fw - fch},{fy + fh} {fx + fch},{fy + fh} "
        f"{fx},{fy + fh - fch} {fx},{fy + fch}"
    )
    parts.extend([
        "",
        "  <!-- Complementary Capabilities Bar -->",
        f'  <polygon points="{foot_pts}" fill="url(#card-bg)" stroke="{t["border"]}" stroke-width="1.3" />',
        f'  <rect x="{fx}" y="{fy + 12}" width="4" height="{fh - 24}" fill="{t["accent"]}" />',
        f'  <text x="54" y="1135" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="13.5" font-weight="700" letter-spacing="1.1">COMPLEMENTARY</text>',
    ])

    chip_x = 196
    for c_item in complementary:
        cw = max(108, round(len(c_item) * 9.5 + 56))
        cy_chip = fy + 14
        icon_svg = _tech_icon(c_item, t["accent"])
        parts.extend([
            f'  <rect x="{chip_x}" y="{cy_chip}" width="{cw}" height="40" rx="7" fill="{t["surface_elevated"]}" stroke="{t["border"]}" stroke-width="1" />',
            f'  <g transform="translate({chip_x + 10}, {cy_chip + 9}) scale(1.35)">{icon_svg}</g>',
            f'  <text x="{chip_x + 40}" y="{cy_chip + 25.5:.1f}" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="15" font-weight="600">{esc(c_item)}</text>',
        ])
        chip_x += cw + 14

    parts.extend([
        f'  <circle cx="876" cy="1130" r="3.5" fill="{t["accent"]}"><animate attributeName="opacity" values="0.35;1;0.35" dur="2.2s" repeatCount="indefinite" /></circle>',
        f'  <text x="1148" y="1135" text-anchor="end" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="12.5">MODULAR ARCHITECTURE · ZERO-JS SVG</text>',
        "</svg>",
    ])
    return "\n".join(parts) + "\n"
