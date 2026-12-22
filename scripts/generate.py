"""Main orchestrator to generate all dark/light Developer Universe SVGs."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from contribution_city import render_contribution_city
from connect import render_connect, render_connect_button
from ecosystem import render_ecosystem
from experience import render_experience
from github_client import fetch_github_data
from hero import render_hero
from languages import render_languages
from signals import render_signals
from svg_utils import ensure_output_dir, load_json
from validate import validate_all
from workflow import render_workflow


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate Developer Universe profile SVGs.")
    parser.add_argument(
        "--offline",
        action="store_true",
        help="Skip GitHub API calls and render static/awaiting-sync states.",
    )
    args = parser.parse_args()

    profile = load_json("profile.json")
    themes = load_json("themes.json")
    tech_config = load_json("technologies.json")
    out_dir = ensure_output_dir()

    github_data = None if args.offline else fetch_github_data(profile["username"])
    if github_data is None:
        print("[INFO] GitHub API data unavailable; rendering honest awaiting-sync state for live modules.")
    else:
        print(f"[INFO] Fetched GitHub data for @{profile['username']} at {github_data['fetched_at']}")

    for theme_key in ("dark", "light"):
        theme = themes[theme_key]
        outputs = {
            f"hero-{theme_key}.svg": render_hero(profile, theme, github_data),
            f"contribution-city-{theme_key}.svg": render_contribution_city(theme, github_data),
            f"developer-signals-{theme_key}.svg": render_signals(theme, github_data),
            f"engineering-ecosystem-{theme_key}.svg": render_ecosystem(tech_config, theme),
            f"experience-{theme_key}.svg": render_experience(theme),
            f"languages-{theme_key}.svg": render_languages(theme, github_data),
            f"workflow-{theme_key}.svg": render_workflow(profile, theme),
            f"connect-{theme_key}.svg": render_connect(profile, theme),
            f"btn-github-{theme_key}.svg": render_connect_button("GitHub", "github", theme),
            f"btn-repos-{theme_key}.svg": render_connect_button("Repositories", "repos", theme),
            f"btn-linkedin-{theme_key}.svg": render_connect_button("LinkedIn", "linkedin", theme),
        }
        for filename, content in outputs.items():
            (out_dir / filename).write_text(content, encoding="utf-8")

    return validate_all(out_dir)


if __name__ == "__main__":
    raise SystemExit(main())
