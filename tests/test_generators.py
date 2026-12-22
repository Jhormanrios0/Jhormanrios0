"""Unit tests for SVG generators and isometric math."""

from __future__ import annotations

import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from connect import render_connect, render_connect_button
from contribution_city import _iso_rotate_project, _level_index, render_contribution_city
from ecosystem import render_ecosystem
from experience import render_experience
from hero import render_hero
from languages import render_languages
from signals import render_signals
from svg_utils import load_json
from workflow import render_workflow


class TestGenerators(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.profile = load_json("profile.json")
        cls.themes = load_json("themes.json")
        cls.tech = load_json("technologies.json")

    def test_isometric_projection_math(self) -> None:
        sx, sy = _iso_rotate_project(0.0, 0.0, 0.0, 100.0, 100.0, 20.0, 10.0)
        self.assertEqual((sx, sy), (100.0, 100.0))
        sx2, sy2 = _iso_rotate_project(2.0, 1.0, 0.0, 100.0, 100.0, 20.0, 10.0)
        self.assertEqual((sx2, sy2), (110.0, 115.0))

    def test_level_index_bounds(self) -> None:
        self.assertEqual(_level_index(0, 10), -1)
        self.assertEqual(_level_index(10, 10), 4)
        self.assertGreaterEqual(_level_index(1, 100), 0)

    def test_all_generators_produce_valid_xml(self) -> None:
        sample_github = {
            "fetched_at": "2026-12-21 00:00 UTC",
            "calendar": {
                "total_contributions": 42,
                "active_days": 10,
                "longest_streak": 4,
                "current_streak": 2,
                "peak_day": {"date": "2026-12-20", "count": 9},
                "start_date": "2025-12-21",
                "end_date": "2026-12-21",
                "weeks": [
                    {
                        "contributionDays": [
                            {"date": "2026-12-20", "contributionCount": 9, "weekday": 0},
                            {"date": "2026-12-21", "contributionCount": 3, "weekday": 1},
                        ]
                    }
                ],
            },
            "signals": {
                "total_contributions": 42,
                "commits_year": 30,
                "prs_year": 8,
                "issues_year": 4,
                "public_repos": 12,
                "followers": 5,
                "stars_total": 14,
                "active_days": 10,
                "longest_streak": 4,
                "current_streak": 2,
            },
            "languages": {
                "repo_count": 10,
                "total_bytes": 100000,
                "items": [{"name": "JavaScript", "bytes": 60000, "share": 60.0}],
            },
        }
        for key in ("dark", "light"):
            theme = self.themes[key]
            svgs = [
                render_hero(self.profile, theme, sample_github),
                render_contribution_city(theme, sample_github),
                render_contribution_city(theme, None),
                render_signals(theme, sample_github),
                render_ecosystem(self.tech, theme),
                render_experience(theme),
                render_languages(theme, sample_github),
                render_languages(theme, None),
                render_workflow(self.profile, theme),
                render_connect(self.profile, theme),
                render_connect_button("GitHub", "github", theme),
                render_connect_button("Repositories", "repos", theme),
                render_connect_button("LinkedIn", "linkedin", theme),
            ]
            for svg in svgs:
                root = ET.fromstring(svg)
                self.assertTrue(root.tag.endswith("svg"))


if __name__ == "__main__":
    unittest.main()
