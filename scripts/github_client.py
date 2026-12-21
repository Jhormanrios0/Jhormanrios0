"""Official GitHub REST & GraphQL API client (zero external dependencies)."""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from datetime import datetime, timezone
from typing import Any

GITHUB_GRAPHQL_URL = "https://api.github.com/graphql"
GITHUB_REST_URL = "https://api.github.com"
TIMEOUT_SECONDS = 15

CONTRIBUTION_QUERY = """
query($login: String!) {
  user(login: $login) {
    followers {
      totalCount
    }
    repositories(ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      totalCount
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
            weekday
          }
        }
      }
    }
  }
}
"""


def _request_json(
    url: str,
    token: str | None = None,
    method: str = "GET",
    payload: dict[str, Any] | None = None,
) -> Any:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "jhormanrios0-profile-generator",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    if data is not None:
        headers["Content-Type"] = "application/json"

    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=TIMEOUT_SECONDS) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _compute_streaks(days: list[dict[str, Any]]) -> dict[str, Any]:
    """Compute active days, longest streak, current streak, and peak day."""
    active_days = 0
    longest_streak = 0
    running = 0
    peak_day = {"date": "", "count": 0}

    for day in days:
        count = int(day.get("contributionCount", 0))
        date_str = str(day.get("date", ""))
        if count > 0:
            active_days += 1
            running += 1
            if running > longest_streak:
                longest_streak = running
        else:
            running = 0

        if count > peak_day["count"]:
            peak_day = {"date": date_str, "count": count}

    # Current streak from most recent day backwards (allow today=0 if yesterday>0)
    current_streak = 0
    if days:
        idx = len(days) - 1
        if int(days[idx].get("contributionCount", 0)) == 0 and idx > 0:
            idx -= 1
        while idx >= 0 and int(days[idx].get("contributionCount", 0)) > 0:
            current_streak += 1
            idx -= 1

    return {
        "active_days": active_days,
        "longest_streak": longest_streak,
        "current_streak": current_streak,
        "peak_day": peak_day,
    }


def fetch_github_data(username: str) -> dict[str, Any] | None:
    """Fetch verified GitHub metrics via GraphQL and REST.

    Returns None when API access is unavailable or rate-limited,
    so callers never fabricate fake data.
    """
    token = os.environ.get("GITHUB_TOKEN", "").strip() or None
    result: dict[str, Any] = {
        "username": username,
        "fetched_at": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "calendar": None,
        "signals": None,
        "languages": None,
    }

    # 1. GraphQL contribution calendar & signals (requires token)
    if token:
        try:
            gql = _request_json(
                GITHUB_GRAPHQL_URL,
                token=token,
                method="POST",
                payload={"query": CONTRIBUTION_QUERY, "variables": {"login": username}},
            )
            user_data = (gql or {}).get("data", {}).get("user")
            if user_data:
                cc = user_data["contributionsCollection"]
                cal = cc["contributionCalendar"]
                weeks = cal["weeks"]
                flat_days = [d for w in weeks for d in w["contributionDays"]]
                streaks = _compute_streaks(flat_days)

                start_date = flat_days[0]["date"] if flat_days else ""
                end_date = flat_days[-1]["date"] if flat_days else ""

                result["calendar"] = {
                    "total_contributions": cal["totalContributions"],
                    "weeks": weeks,
                    "start_date": start_date,
                    "end_date": end_date,
                    **streaks,
                }
                result["signals"] = {
                    "total_contributions": cal["totalContributions"],
                    "commits_year": cc["totalCommitContributions"],
                    "prs_year": cc["totalPullRequestContributions"],
                    "issues_year": cc["totalIssueContributions"],
                    "public_repos": user_data["repositories"]["totalCount"],
                    "followers": user_data["followers"]["totalCount"],
                    "stars_total": 0,
                    **streaks,
                }
        except (urllib.error.URLError, KeyError, ValueError, TimeoutError):
            pass

    # 2. REST public repositories & language bytes (works with or without token)
    try:
        repos = _request_json(
            f"{GITHUB_REST_URL}/users/{username}/repos?per_page=100&type=owner",
            token=token,
        )
        if isinstance(repos, list):
            own_repos = [
                r for r in repos if not r.get("fork") and not r.get("archived")
            ]
            stars_total = sum(int(r.get("stargazers_count", 0)) for r in own_repos)
            if result["signals"] is not None:
                result["signals"]["stars_total"] = stars_total

            lang_totals: dict[str, int] = {}
            for repo in own_repos:
                lang_url = repo.get("languages_url")
                if not lang_url:
                    continue
                try:
                    repo_langs = _request_json(lang_url, token=token)
                    if isinstance(repo_langs, dict):
                        for lang, byte_count in repo_langs.items():
                            lang_totals[lang] = lang_totals.get(lang, 0) + int(byte_count)
                except (urllib.error.URLError, ValueError, TimeoutError):
                    continue

            if lang_totals:
                total_bytes = sum(lang_totals.values())
                sorted_langs = sorted(
                    lang_totals.items(), key=lambda kv: kv[1], reverse=True
                )
                result["languages"] = {
                    "repo_count": len(own_repos),
                    "total_bytes": total_bytes,
                    "items": [
                        {
                            "name": name,
                            "bytes": b,
                            "share": (b / total_bytes * 100.0) if total_bytes else 0.0,
                        }
                        for name, b in sorted_langs[:8]
                    ],
                }
    except (urllib.error.URLError, ValueError, TimeoutError):
        pass

    if not any([result["calendar"], result["signals"], result["languages"]]):
        return None
    return result
