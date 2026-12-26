#!/usr/bin/env python3
"""Refresh profile/stats.json and all 10 animated dark/light SVG profile cards.

Self-contained (Python 3 standard library only). Uses GITHUB_TOKEN / GH_TOKEN
for direct GitHub GraphQL API calls, or falls back to `gh api graphql` locally.
Keeps hero-dark.png and hero-light.png untouched.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape

DEFAULT_USERNAME = "sezercoder-bot"
GRAPHQL_URL = "https://api.github.com/graphql"

GRAPHQL_QUERY = """
query($login: String!, $cursor: String) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
            contributionLevel
          }
        }
      }
    }
    repositories(
      first: 100
      after: $cursor
      privacy: PUBLIC
      ownerAffiliations: OWNER
      orderBy: { field: NAME, direction: ASC }
    ) {
      pageInfo {
        hasNextPage
        endCursor
      }
      nodes {
        name
        primaryLanguage {
          name
          color
        }
        stargazerCount
        forkCount
      }
    }
  }
}
""".strip()

THEMES: dict[str, dict[str, Any]] = {
    "dark": {
        "bg": "#0f131a",
        "border": "#21262d",
        "accent": "#c9a86a",
        "text": "#f0f3f6",
        "text_muted": "#9aa4b2",
        "text_dim": "#6e7681",
        "surface": "#1c212b",
        "card_box": "#141923",
        "heatmap": ["#161b22", "#3b321e", "#6b5831", "#9e8147", "#c9a86a"],
    },
    "light": {
        "bg": "#f6f8fa",
        "border": "#d0d7de",
        "accent": "#8a6d3b",
        "text": "#1f2328",
        "text_muted": "#57606a",
        "text_dim": "#6e7781",
        "surface": "#eaeef2",
        "card_box": "#ffffff",
        "heatmap": ["#ebedf0", "#e6dbc2", "#cfb886", "#b09356", "#8a6d3b"],
    },
}

LANGUAGE_COLORS: dict[str, str] = {
    "Python": "#3572A5",
    "C++": "#f34b7d",
    "JavaScript": "#f1e05a",
    "Rust": "#dea584",
    "TypeScript": "#3178c6",
    "Go": "#00ADD8",
    "Shell": "#89e051",
    "C": "#555555",
    "Lua": "#000080",
    "HTML": "#e34c26",
    "CSS": "#563d7c",
    "Releases": "#6e7681",
}

LEVEL_MAP: dict[str, int] = {
    "NONE": 0,
    "FIRST_QUARTILE": 1,
    "SECOND_QUARTILE": 2,
    "THIRD_QUARTILE": 3,
    "FOURTH_QUARTILE": 4,
}

BASE_CSS = """
  * { box-sizing: border-box; }
  .mono { font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }
  .sans { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; }
  .fade-in {
    opacity: 0;
    animation: fadeUp 0.7s cubic-bezier(0.22, 1, 0.36, 1) var(--d, 0s) forwards;
  }
  .pulse-dot {
    animation: pulseDot 2.8s ease-in-out infinite;
  }
  @keyframes fadeUp {
    from { opacity: 0; transform: translateY(5px); }
    to { opacity: 1; transform: translateY(0); }
  }
  @keyframes pulseDot {
    0%, 100% { opacity: 0.45; }
    50% { opacity: 1; }
  }
  @media (prefers-reduced-motion: reduce) {
    *, *::before, *::after { animation: none !important; transition: none !important; }
    .fade-in { opacity: 1 !important; transform: none !important; }
  }
"""


def _graphql_via_http(token: str, variables: dict[str, Any]) -> dict[str, Any]:
    payload = json.dumps({"query": GRAPHQL_QUERY, "variables": variables}).encode("utf-8")
    req = urllib.request.Request(
        GRAPHQL_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "sezercoder-bot-profile-updater",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"GitHub GraphQL HTTP {exc.code}: {detail}") from exc
    if "errors" in body:
        raise RuntimeError(f"GitHub GraphQL errors: {body['errors']}")
    return body["data"]


def _graphql_via_gh(variables: dict[str, Any]) -> dict[str, Any]:
    cmd = ["gh", "api", "graphql", "-f", f"query={GRAPHQL_QUERY}"]
    for key, value in variables.items():
        if value is not None:
            cmd.extend(["-f", f"{key}={value}"])
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        raise RuntimeError(f"gh api graphql failed ({proc.returncode}): {proc.stderr.strip()}")
    body = json.loads(proc.stdout)
    if "errors" in body:
        raise RuntimeError(f"GitHub GraphQL errors: {body['errors']}")
    return body["data"]


def fetch_profile_data(username: str) -> tuple[list[dict[str, Any]], dict[str, str], dict[str, Any]]:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    repos: list[dict[str, Any]] = []
    lang_colors: dict[str, str] = dict(LANGUAGE_COLORS)
    calendar: dict[str, Any] | None = None
    cursor: str | None = None

    while True:
        variables: dict[str, Any] = {"login": username}
        if cursor is not None:
            variables["cursor"] = cursor
        data = _graphql_via_http(token, variables) if token else _graphql_via_gh(variables)
        user = data.get("user")
        if not user:
            raise RuntimeError(f"GitHub user not found: {username}")

        if calendar is None:
            calendar = user["contributionsCollection"]["contributionCalendar"]

        repo_conn = user["repositories"]
        for node in repo_conn.get("nodes", []):
            if not node:
                continue
            name = node["name"]
            if name.lower() == username.lower():
                continue
            primary = node.get("primaryLanguage")
            lang_name = primary["name"] if primary else None
            if primary and primary.get("color"):
                lang_colors.setdefault(lang_name, primary["color"])
            repos.append(
                {
                    "name": name,
                    "language": lang_name,
                    "stars": int(node.get("stargazerCount", 0)),
                    "forks": int(node.get("forkCount", 0)),
                }
            )

        page_info = repo_conn.get("pageInfo") or {}
        if page_info.get("hasNextPage") and page_info.get("endCursor"):
            cursor = page_info["endCursor"]
        else:
            break

    repos.sort(key=lambda r: r["name"].lower())
    assert calendar is not None
    return repos, lang_colors, calendar


def compute_contribution_stats(calendar: dict[str, Any]) -> dict[str, Any]:
    weeks = calendar.get("weeks", [])
    days: list[dict[str, Any]] = []
    for week in weeks:
        for day in week.get("contributionDays", []):
            days.append(day)
    days.sort(key=lambda d: d["date"])

    active_days = sum(1 for d in days if int(d.get("contributionCount", 0)) > 0)

    longest_streak = 0
    running = 0
    for d in days:
        if int(d.get("contributionCount", 0)) > 0:
            running += 1
            if running > longest_streak:
                longest_streak = running
        else:
            running = 0

    current_streak = 0
    if days:
        idx = len(days) - 1
        # If today has 0 contributions so far, count ongoing streak ending yesterday.
        if int(days[idx].get("contributionCount", 0)) == 0 and idx > 0:
            idx -= 1
        while idx >= 0 and int(days[idx].get("contributionCount", 0)) > 0:
            current_streak += 1
            idx -= 1

    return {
        "total": int(calendar.get("totalContributions", 0)),
        "active_days": active_days,
        "longest_streak": longest_streak,
        "current_streak": current_streak,
        "weeks": weeks[-53:],
    }


def render_about_svg(theme: dict[str, Any]) -> str:
    commits = [
        (
            "0.12s",
            52,
            True,
            "a8f3c1e",
            "feat(security)",
            True,
            "Offline Windows/Linux sign-in correlation, SHA-256 verification & UTC timelines",
        ),
        (
            "0.26s",
            86,
            False,
            "7d4e29b",
            "feat(local-ai)",
            False,
            "50+ zero-dependency AI tools, MCP server, Ollama runner & benchmark harness",
        ),
        (
            "0.40s",
            120,
            False,
            "4c19a0f",
            "feat(systems)",
            False,
            "Rust Linux monitor, C++ CANBus simulator, Qt 6 tools & Raspberry Pi dashboards",
        ),
        (
            "0.54s",
            154,
            False,
            "1b9e6d2",
            "env(setup)",
            False,
            "Local-first engineering on Debian Linux, Hyprland, C++, Python, Rust & TypeScript",
        ),
    ]

    rows: list[str] = []
    for delay, cy, filled, sha, scope, has_head, desc in commits:
        dot_fill = theme["accent"] if filled else theme["bg"]
        text_y = cy + 4
        badge = ""
        desc_x = 242
        if has_head:
            badge = (
                f'<rect x="242" y="{cy - 8}" width="92" height="17" rx="3" '
                f'fill="{theme["surface"]}" stroke="{theme["accent"]}" stroke-width="0.8"/>'
                f'<text x="288" y="{text_y}" text-anchor="middle" font-size="9.5" '
                f'font-weight="600" fill="{theme["accent"]}" class="mono">HEAD → main</text>'
            )
            desc_x = 346
        rows.append(
            f'  <g class="fade-in" style="--d:{delay}">\n'
            f'    <circle cx="34" cy="{cy}" r="4.5" fill="{dot_fill}" stroke="{theme["accent"]}" stroke-width="1.5"/>\n'
            f'    <text x="52" y="{text_y}" font-size="11.5" font-weight="600" fill="{theme["accent"]}" class="mono">{escape(sha)}</text>\n'
            f'    <text x="122" y="{text_y}" font-size="11.5" font-weight="600" fill="{theme["text"]}" class="mono">{escape(scope)}</text>\n'
            f"    {badge}\n"
            f'    <text x="{desc_x}" y="{text_y}" font-size="12.5" fill="{theme["text_muted"]}" class="sans">{escape(desc)}</text>\n'
            f"  </g>"
        )

    rows_svg = "\n".join(rows)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="196" viewBox="0 0 1000 196" role="img" aria-label="ABOUT // git log --graph --oneline">
  <title>ABOUT // git log --graph --oneline</title>
  <style><![CDATA[
    {BASE_CSS}
    .branch-draw {{
      stroke-dasharray: 120;
      stroke-dashoffset: 120;
      animation: drawBranch 0.9s cubic-bezier(0.22, 1, 0.36, 1) 0.05s forwards;
    }}
    @keyframes drawBranch {{
      to {{ stroke-dashoffset: 0; }}
    }}
  ]]></style>
  <rect x="0.5" y="0.5" width="999" height="195" rx="6" fill="{theme["bg"]}" stroke="{theme["border"]}" stroke-width="1"/>
  <text x="24" y="26" font-size="10.5" font-weight="600" fill="{theme["accent"]}" class="mono" letter-spacing="1.6">ABOUT // git log --graph --oneline</text>
  <circle cx="974" cy="22" r="3" fill="{theme["accent"]}" class="pulse-dot"/>
  <line x1="24" y1="36" x2="976" y2="36" stroke="{theme["border"]}" stroke-width="1"/>

  <line x1="34" y1="52" x2="34" y2="156" stroke="{theme["border"]}" stroke-width="1.5" class="branch-draw"/>

{rows_svg}
</svg>
"""


def render_overview_svg(
    theme: dict[str, Any],
    as_of: str,
    repos: list[dict[str, Any]],
    lang_colors: dict[str, str],
) -> str:
    total_repos = len(repos)
    total_stars = sum(int(r.get("stars", 0)) for r in repos)

    counts: Counter[str] = Counter()
    for r in repos:
        counts[r["language"] or "Releases"] += 1

    # Order real languages by descending count, then alphabetically; put "Releases" last.
    ordered_langs = sorted(
        (item for item in counts.items() if item[0] != "Releases"),
        key=lambda kv: (-kv[1], kv[0].lower()),
    )
    if "Releases" in counts:
        ordered_langs.append(("Releases", counts["Releases"]))

    bar_total_width = 952.0
    bar_x = 24.0
    bar_rects: list[str] = []
    legend_items: list[str] = []

    legend_x = 28
    for idx, (lang, count) in enumerate(ordered_langs):
        color = lang_colors.get(lang, "#6e7681")
        if total_repos > 0:
            if idx == len(ordered_langs) - 1:
                seg_w = max(0.0, (24.0 + bar_total_width) - bar_x)
            else:
                seg_w = bar_total_width * (count / total_repos)
            bar_rects.append(
                f'<rect x="{bar_x:.1f}" y="86" width="{seg_w:.1f}" height="6" fill="{color}"/>'
            )
            bar_x += seg_w

        label = f"{lang} ({count})"
        delay = 0.35 + idx * 0.08
        if legend_x + len(label) * 7 + 20 <= 976:
            legend_items.append(
                f'<g class="fade-in" style="--d:{delay:.2f}s">'
                f'<circle cx="{legend_x}" cy="108" r="3.5" fill="{color}"/>'
                f'<text x="{legend_x + 10}" y="112" font-size="11.5" fill="{theme["text_muted"]}" class="mono">{escape(label)}</text>'
                f"</g>"
            )
            step = 155 if len(label) >= 13 else 135
            legend_x += step

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="128" viewBox="0 0 1000 128" role="img" aria-label="TELEMETRY // repository snapshot and languages">
  <title>TELEMETRY // repository snapshot and languages</title>
  <style><![CDATA[
    {BASE_CSS}
    .bar-reveal {{
      transform-box: fill-box;
      transform-origin: left center;
      transform: scaleX(0);
      animation: barGrow 1.1s cubic-bezier(0.22, 1, 0.36, 1) 0.25s forwards;
    }}
    @keyframes barGrow {{
      to {{ transform: scaleX(1); }}
    }}
  ]]></style>
  <rect x="0.5" y="0.5" width="999" height="127" rx="6" fill="{theme["bg"]}" stroke="{theme["border"]}" stroke-width="1"/>
  <text x="24" y="22" font-size="10" font-weight="600" fill="{theme["accent"]}" class="mono" letter-spacing="1.5">TELEMETRY // SNAPSHOT {escape(as_of)}</text>
  <circle cx="974" cy="18" r="3" fill="{theme["accent"]}" class="pulse-dot"/>

  <g class="fade-in" style="--d:0.08s">
    <text x="24" y="42" font-size="10" font-weight="600" fill="{theme["text_dim"]}" class="mono" letter-spacing="1.3">PUBLIC REPOS</text>
    <text x="24" y="66" font-size="21" font-weight="700" fill="{theme["text"]}" class="sans">{total_repos}</text>
  </g>
  <line x1="185" y1="32" x2="185" y2="70" stroke="{theme["border"]}" stroke-width="1"/>

  <g class="fade-in" style="--d:0.16s">
    <text x="210" y="42" font-size="10" font-weight="600" fill="{theme["text_dim"]}" class="mono" letter-spacing="1.3">TOTAL STARS</text>
    <text x="210" y="66" font-size="21" font-weight="700" fill="{theme["text"]}" class="sans">{total_stars}</text>
  </g>
  <line x1="365" y1="32" x2="365" y2="70" stroke="{theme["border"]}" stroke-width="1"/>

  <g class="fade-in" style="--d:0.24s">
    <text x="390" y="42" font-size="10" font-weight="600" fill="{theme["text_dim"]}" class="mono" letter-spacing="1.3">PRIMARY FOCUS</text>
    <text x="390" y="64" font-size="15" font-weight="600" fill="{theme["text"]}" class="sans">Security · Local AI · Systems</text>
  </g>
  <line x1="690" y1="32" x2="690" y2="70" stroke="{theme["border"]}" stroke-width="1"/>

  <g class="fade-in" style="--d:0.32s">
    <text x="715" y="42" font-size="10" font-weight="600" fill="{theme["text_dim"]}" class="mono" letter-spacing="1.3">ENVIRONMENT</text>
    <text x="715" y="64" font-size="15" font-weight="600" fill="{theme["text"]}" class="sans">Debian Linux · Embedded</text>
  </g>

  <rect x="24" y="86" width="952" height="6" rx="3" fill="{theme["surface"]}"/>
  <g class="bar-reveal">{"".join(bar_rects)}</g>
  <g>{"".join(legend_items)}</g>
</svg>
"""


def render_streak_svg(theme: dict[str, Any], contrib: dict[str, Any]) -> str:
    palette = theme["heatmap"]
    legend_rects = "".join(
        f'<rect x="{860 + idx * 16}" y="20" width="11" height="11" rx="2" fill="{color}"/>'
        for idx, color in enumerate(palette)
    )

    cells: list[str] = []
    weeks = contrib["weeks"]
    for col, week in enumerate(weeks):
        x = 24.0 + col * 17.5
        for day in week.get("contributionDays", []):
            day_date = dt.date.fromisoformat(day["date"])
            # GitHub weeks run Sunday (0) .. Saturday (6)
            row = (day_date.weekday() + 1) % 7
            y = 76.0 + row * 17.5
            level = LEVEL_MAP.get(day.get("contributionLevel", "NONE"), 0)
            fill = palette[level]
            if level > 0:
                delay = col * 0.04
                cells.append(
                    f'<rect x="{x:.1f}" y="{y:.1f}" width="13" height="13" rx="2.5" '
                    f'fill="{fill}" class="active-cell" style="--d:{delay:.2f}s"/>'
                )
            else:
                cells.append(
                    f'<rect x="{x:.1f}" y="{y:.1f}" width="13" height="13" rx="2.5" fill="{fill}"/>'
                )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="214" viewBox="0 0 1000 214" role="img" aria-label="ACTIVITY // 52-week contribution graph">
  <title>ACTIVITY // 52-week contribution graph</title>
  <style><![CDATA[
    {BASE_CSS}
    .active-cell {{
      animation: cellWave 5.5s ease-in-out var(--d, 0s) infinite;
    }}
    @keyframes cellWave {{
      0%, 70%, 100% {{ opacity: 1; }}
      35% {{ opacity: 0.55; }}
    }}
  ]]></style>
  <rect x="0.5" y="0.5" width="999" height="213" rx="6" fill="{theme["bg"]}" stroke="{theme["border"]}" stroke-width="1"/>
  <text x="24" y="26" font-size="10.5" font-weight="600" fill="{theme["accent"]}" class="mono" letter-spacing="1.6">ACTIVITY // 52-WEEK CONTRIBUTIONS</text>

  <text x="822" y="29" font-size="10" fill="{theme["text_dim"]}" class="mono">Less</text>
  {legend_rects}
  <text x="946" y="29" font-size="10" fill="{theme["text_dim"]}" class="mono">More</text>

  <g class="fade-in" style="--d:0.08s">
    <text x="24" y="54" font-size="11" fill="{theme["text_dim"]}" class="mono">TOTAL: <tspan font-weight="700" fill="{theme["text"]}">{contrib["total"]}</tspan></text>
    <text x="175" y="54" font-size="11" fill="{theme["text_dim"]}" class="mono">ACTIVE DAYS: <tspan font-weight="700" fill="{theme["text"]}">{contrib["active_days"]}</tspan></text>
    <text x="360" y="54" font-size="11" fill="{theme["text_dim"]}" class="mono">LONGEST STREAK: <tspan font-weight="700" fill="{theme["text"]}">{contrib["longest_streak"]}d</tspan></text>
    <text x="565" y="54" font-size="11" fill="{theme["text_dim"]}" class="mono">CURRENT STREAK: <tspan font-weight="700" fill="{theme["accent"]}">{contrib["current_streak"]}d</tspan></text>
  </g>

  {"".join(cells)}
</svg>
"""


def render_workflow_svg(theme: dict[str, Any]) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="132" viewBox="0 0 1000 132" role="img" aria-label="PIPELINE // offline evidence workflow">
  <title>PIPELINE // offline evidence workflow</title>
  <style><![CDATA[
    {BASE_CSS}
    .packet-1 {{
      stroke-dasharray: 10 42;
      animation: flowPulse 2.8s linear infinite;
    }}
    .packet-2 {{
      stroke-dasharray: 10 42;
      animation: flowPulse 2.8s linear 1.4s infinite;
    }}
    @keyframes flowPulse {{
      from {{ stroke-dashoffset: 52; }}
      to {{ stroke-dashoffset: 0; }}
    }}
  ]]></style>
  <rect x="0.5" y="0.5" width="999" height="131" rx="6" fill="{theme["bg"]}" stroke="{theme["border"]}" stroke-width="1"/>
  <text x="24" y="26" font-size="10.5" font-weight="600" fill="{theme["accent"]}" class="mono" letter-spacing="1.6">PIPELINE // OFFLINE EVIDENCE WORKFLOW</text>
  <circle cx="974" cy="22" r="3" fill="{theme["accent"]}" class="pulse-dot"/>

  <g class="fade-in" style="--d:0.1s">
    <rect x="24" y="42" width="290" height="68" rx="4" fill="{theme["card_box"]}" stroke="{theme["border"]}" stroke-width="1"/>
    <text x="38" y="65" font-size="13" font-weight="700" fill="{theme["text"]}" class="mono">01 · AĞKOR</text>
    <text x="38" y="88" font-size="12.5" fill="{theme["text_muted"]}" class="sans">Sign-in correlation &amp; UTC alert chains</text>
  </g>

  <line x1="316" y1="76" x2="350" y2="76" stroke="{theme["border"]}" stroke-width="1.5"/>
  <line x1="316" y1="76" x2="350" y2="76" stroke="{theme["accent"]}" stroke-width="2" class="packet-1"/>
  <path d="M344 72 L351 76 L344 80" fill="none" stroke="{theme["accent"]}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>

  <g class="fade-in" style="--d:0.22s">
    <rect x="355" y="42" width="290" height="68" rx="4" fill="{theme["card_box"]}" stroke="{theme["border"]}" stroke-width="1"/>
    <text x="369" y="65" font-size="13" font-weight="700" fill="{theme["text"]}" class="mono">02 · LOCAL WORKSPACE</text>
    <text x="369" y="88" font-size="12.5" fill="{theme["text_muted"]}" class="sans">SHA-256 integrity &amp; offline artifacts</text>
  </g>

  <line x1="647" y1="76" x2="681" y2="76" stroke="{theme["border"]}" stroke-width="1.5"/>
  <line x1="647" y1="76" x2="681" y2="76" stroke="{theme["accent"]}" stroke-width="2" class="packet-2"/>
  <path d="M675 72 L682 76 L675 80" fill="none" stroke="{theme["accent"]}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>

  <g class="fade-in" style="--d:0.34s">
    <rect x="686" y="42" width="290" height="68" rx="4" fill="{theme["card_box"]}" stroke="{theme["border"]}" stroke-width="1"/>
    <text x="700" y="65" font-size="13" font-weight="700" fill="{theme["text"]}" class="mono">03 · NOVA CORE</text>
    <text x="700" y="88" font-size="12.5" fill="{theme["text_muted"]}" class="sans">C++/Python task kernel &amp; checklists</text>
  </g>
</svg>
"""


def render_footer_svg(theme: dict[str, Any], username: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="56" viewBox="0 0 1000 56" role="img" aria-label="git push origin main">
  <title>git push origin main</title>
  <style><![CDATA[
    {BASE_CSS}
    .blink {{
      animation: blinkCursor 1.2s steps(1) infinite;
    }}
    @keyframes blinkCursor {{
      0%, 49% {{ opacity: 1; }}
      50%, 100% {{ opacity: 0; }}
    }}
  ]]></style>
  <rect x="0.5" y="0.5" width="999" height="55" rx="6" fill="{theme["bg"]}" stroke="{theme["border"]}" stroke-width="1"/>
  <text x="24" y="33" font-size="13" font-weight="600" fill="{theme["accent"]}" class="mono">$</text>
  <text x="42" y="33" font-size="13" fill="{theme["text"]}" class="mono">git push origin main</text>
  <rect x="212" y="21" width="8" height="15" rx="1" fill="{theme["accent"]}" class="blink"/>
  <text x="976" y="33" text-anchor="end" font-size="11.5" fill="{theme["text_dim"]}" class="mono">branch: main  ·  @{escape(username)}  ·  Türkiye</text>
</svg>
"""


def validate_and_write_svg(path: Path, content: str) -> None:
    ET.fromstring(content.encode("utf-8"))
    path.write_text(content, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Refresh GitHub profile stats and animated SVG cards.")
    parser.add_argument("--username", default=DEFAULT_USERNAME, help="GitHub username (default: sezercoder-bot)")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    stats_path = repo_root / "profile" / "stats.json"
    cards_dir = repo_root / "profile" / "cards"
    cards_dir.mkdir(parents=True, exist_ok=True)

    as_of = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    repos, lang_colors, calendar = fetch_profile_data(args.username)
    contrib = compute_contribution_stats(calendar)

    stats_payload = {
        "as_of": as_of,
        "scope": "Public project repositories, excluding the profile repository.",
        "contributions": {
            "total": contrib["total"],
            "active_days": contrib["active_days"],
            "longest_streak": contrib["longest_streak"],
            "current_streak": contrib["current_streak"],
        },
        "repositories": repos,
    }
    stats_path.write_text(json.dumps(stats_payload, indent=2) + "\n", encoding="utf-8")

    written: list[Path] = []
    for mode, theme in THEMES.items():
        outputs = {
            f"about-{mode}.svg": render_about_svg(theme),
            f"overview-{mode}.svg": render_overview_svg(theme, as_of, repos, lang_colors),
            f"streak-{mode}.svg": render_streak_svg(theme, contrib),
            f"workflow-{mode}.svg": render_workflow_svg(theme),
            f"footer-{mode}.svg": render_footer_svg(theme, args.username),
        }
        for filename, svg_text in outputs.items():
            target = cards_dir / filename
            validate_and_write_svg(target, svg_text)
            written.append(target)

    print(
        f"Updated {stats_path.relative_to(repo_root)} and {len(written)} SVG cards "
        f"({len(repos)} repos, {sum(r['stars'] for r in repos)} stars, "
        f"{contrib['total']} contributions, {contrib['active_days']} active days, "
        f"longest {contrib['longest_streak']}d, current {contrib['current_streak']}d)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
