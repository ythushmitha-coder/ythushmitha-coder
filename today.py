#!/usr/bin/env python3
"""Fetch live GitHub stats for Yasiru Thushmitha and render dark_mode.svg & light_mode.svg.

Uses only the Python standard library so GitHub Actions runs instantly with zero pip installs.
Works with public GITHUB_TOKEN by default; add an ACCESS_TOKEN secret for private/GraphQL totals.
"""

from __future__ import annotations

import datetime as dt
import json
import os
import urllib.error
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent
USERNAME = os.environ.get("USER_NAME", "ythushmitha-coder").strip() or "ythushmitha-coder"
TOKEN = (
    os.environ.get("ACCESS_TOKEN", "").strip()
    or os.environ.get("GITHUB_TOKEN", "").strip()
)

Y_PATH = "M 130 100 L 250 240 L 370 100 L 285 270 L 260 440 L 240 440 L 215 270 Z"


def _headers(extra: dict[str, str] | None = None) -> dict[str, str]:
    headers = {
        "User-Agent": f"{USERNAME}-profile-bot",
        "Accept": "application/vnd.github+json",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    if extra:
        headers.update(extra)
    return headers


def gh_get(url: str) -> dict | list:
    req = urllib.request.Request(url, headers=_headers())
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def gh_graphql(query: str, variables: dict) -> dict | None:
    if not TOKEN:
        return None
    body = json.dumps({"query": query, "variables": variables}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=body,
        headers=_headers({"Content-Type": "application/json"}),
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
        return payload.get("data")


def format_account_age(created_iso: str) -> str:
    try:
        created = dt.datetime.fromisoformat(created_iso.replace("Z", "+00:00"))
    except ValueError:
        return "2026"
    now = dt.datetime.now(dt.timezone.utc)
    days = max((now - created).days, 0)
    years, rem = divmod(days, 365)
    months, rem_days = divmod(rem, 30)
    parts = []
    if years:
        parts.append(f"{years}y")
    if months or years:
        parts.append(f"{months}m")
    parts.append(f"{rem_days}d")
    return " ".join(parts)


def collect_stats() -> dict:
    user = gh_get(f"https://api.github.com/users/{USERNAME}")
    assert isinstance(user, dict)
    repos_raw = gh_get(
        f"https://api.github.com/users/{USERNAME}/repos?per_page=100&type=owner&sort=pushed"
    )
    repos = repos_raw if isinstance(repos_raw, list) else []
    own_repos = [r for r in repos if not r.get("fork")]

    stars = sum(int(r.get("stargazers_count", 0)) for r in own_repos)
    forks = sum(int(r.get("forks_count", 0)) for r in own_repos)

    lang_counts: dict[str, int] = {}
    for repo in own_repos:
        lang = repo.get("language")
        if lang:
            lang_counts[lang] = lang_counts.get(lang, 0) + 1
    top_langs = [
        k for k, _ in sorted(lang_counts.items(), key=lambda kv: (-kv[1], kv[0]))[:4]
    ]
    top_lang_str = ", ".join(top_langs) if top_langs else "Rust, TypeScript"

    # Optional GraphQL enrichments when a token with read scope is present
    total_commits: int | None = None
    total_prs: int | None = None
    total_issues: int | None = None
    try:
        data = gh_graphql(
            """
            query($login: String!) {
              user(login: $login) {
                contributionsCollection {
                  totalCommitContributions
                  restrictedContributionsCount
                }
                pullRequests { totalCount }
                issues { totalCount }
              }
            }
            """,
            {"login": USERNAME},
        )
        if data and data.get("user"):
            u = data["user"]
            cc = u.get("contributionsCollection", {})
            total_commits = int(cc.get("totalCommitContributions", 0)) + int(
                cc.get("restrictedContributionsCount", 0)
            )
            total_prs = int(u.get("pullRequests", {}).get("totalCount", 0))
            total_issues = int(u.get("issues", {}).get("totalCount", 0))
    except (urllib.error.URLError, KeyError, ValueError, TypeError):
        pass

    latest_candidates = [r["name"] for r in own_repos if r.get("name", "").lower() != USERNAME.lower()]
    latest_repo = latest_candidates[0] if latest_candidates else (own_repos[0]["name"] if own_repos else "queststub-v1")
    now_utc = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    return {
        "login": user.get("login", USERNAME),
        "name": "Yasiru Thushmitha",
        "repos": int(user.get("public_repos", len(own_repos))),
        "followers": int(user.get("followers", 0)),
        "following": int(user.get("following", 0)),
        "stars": stars,
        "forks": forks,
        "top_langs": top_lang_str,
        "latest_repo": latest_repo,
        "uptime": format_account_age(str(user.get("created_at", "2026-03-24T05:33:58Z"))),
        "commits": total_commits,
        "prs": total_prs,
        "issues": total_issues,
        "updated": now_utc,
    }


def build_terminal_svg(stats: dict, theme: str) -> str:
    if theme == "dark":
        bg = "#0d1117"
        bar_bg = "#161b22"
        panel = "#111827"
        border = "#21262d"
        title = "#f0f6fc"
        key = "#fbbf24"
        val = "#a5d6ff"
        cc = "#484f58"
        accent = "#00f5ff"
        indigo = "#818cf8"
        green = "#3fb950"
        purple = "#c084fc"
        muted = "#8b949e"
        pill_bg = "#064e3b"
    else:
        bg = "#ffffff"
        bar_bg = "#f1f5f9"
        panel = "#f8fafc"
        border = "#d0d7de"
        title = "#0f172a"
        key = "#b45309"
        val = "#0369a1"
        cc = "#94a3b8"
        accent = "#0284c7"
        indigo = "#4f46e5"
        green = "#059669"
        purple = "#7c3aed"
        muted = "#475569"
        pill_bg = "#d1fae5"

    def kv(y: int, label: str, value: str, vcolor: str = val, extra: str = "") -> str:
        dots = "." * max(2, 22 - len(label))
        return (
            f'  <text x="372" y="{y}" class="mono">'
            f'<tspan class="k">{escape(label)}</tspan>'
            f'<tspan class="cc"> {dots} </tspan>'
            f'<tspan fill="{vcolor}">{escape(value)}</tspan>{extra}</text>'
        )

    commits_line = (
        f"{stats['commits']:,} commits"
        if stats["commits"] is not None
        else "Live API"
    )
    pr_issue_line = (
        f"{stats['prs']} PRs  |  {stats['issues']} issues"
        if stats["prs"] is not None and stats["issues"] is not None
        else f"Latest: {stats['latest_repo']}"
    )
    follower_lbl = "follower" if stats["followers"] == 1 else "followers"

    rows = "\n".join(
        [
            kv(118, "OS", "Windows 11 / Linux / Web", val),
            kv(142, "Uptime", stats["uptime"], green),
            kv(166, "Host", "yasiruind.space", val),
            kv(190, "Role", "Web · Software · Cybersec", purple),
            kv(214, "Languages.Code", "Rust, TS, JS, Python", val),
            kv(238, "Languages.Active", stats["top_langs"], accent),
            kv(262, "Stack.Web", "Node.js, Express, React, Tailwind", val),
            kv(286, "IDE", "VS Code, Git, Docker, Figma", val),
            f'  <text x="372" y="318" class="mono" font-weight="700" fill="{title}">- Contact</text><text x="458" y="318" class="cc">{"─" * 38}</text>',
            kv(342, "Email", "itzyassa@pm.me", val),
            kv(366, "X / Telegram", "@blexgz", val),
            kv(390, "Discord", "dsc.gg/yasiru", indigo),
            f'  <text x="372" y="422" class="mono" font-weight="700" fill="{title}">- GitHub Stats</text><text x="502" y="422" class="cc">{"─" * 34}</text>',
            kv(
                446,
                "Repos / Stars",
                f"{stats['repos']} public  |  {stats['stars']} stars  |  {stats['forks']} forks",
                green,
            ),
            kv(
                470,
                "Network",
                f"{stats['followers']} {follower_lbl}  |  {stats['following']} following",
                val,
            ),
            kv(494, "Activity", f"{commits_line}  ·  {pr_issue_line}", accent),
        ]
    )

    return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 538" width="1000" height="538" role="img" aria-label="Yasiru Thushmitha Live Terminal Profile Card">
  <defs>
    <linearGradient id="brandY" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{accent}"/>
      <stop offset="55%" stop-color="#0044C2"/>
      <stop offset="100%" stop-color="{purple}"/>
    </linearGradient>
    <linearGradient id="hdrBar" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}"/>
      <stop offset="55%" stop-color="{indigo}"/>
      <stop offset="100%" stop-color="{green}"/>
    </linearGradient>
    <clipPath id="cardClip">
      <rect x="0" y="0" width="1000" height="538" rx="16"/>
    </clipPath>
  </defs>
  <style>
    .mono {{ font-family: 'JetBrains Mono', 'Fira Code', Consolas, monospace; font-size: 14px; white-space: pre; }}
    .k {{ fill: {key}; font-weight: 600; }}
    .cc {{ fill: {cc}; }}
    .cur {{ animation: blink 1s step-end infinite; }}
    @keyframes blink {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0; }} }}
    .bob {{ animation: bob 4.5s ease-in-out infinite; }}
    @keyframes bob {{ 0%, 100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-5px); }} }}
  </style>

  <g clip-path="url(#cardClip)">
    <rect width="1000" height="538" fill="{bg}"/>

    <!-- Terminal Title Bar -->
    <rect width="1000" height="42" fill="{bar_bg}"/>
    <circle cx="24" cy="21" r="6" fill="#ff5f56"/>
    <circle cx="44" cy="21" r="6" fill="#ffbd2e"/>
    <circle cx="64" cy="21" r="6" fill="#27c93f"/>
    <text x="500" y="26" text-anchor="middle" font-family="'JetBrains Mono', Consolas, monospace" font-size="12.5" font-weight="600" fill="{muted}">{escape(stats['login'])}@github:~ — fastfetch --live</text>
    <rect x="866" y="10" width="112" height="22" rx="11" fill="{pill_bg}"/>
    <circle cx="881" cy="21" r="3.4" fill="{green}">
      <animate attributeName="opacity" values="1;0.3;1" dur="1.8s" repeatCount="indefinite"/>
    </circle>
    <text x="891" y="24.5" font-family="'JetBrains Mono', Consolas, monospace" font-size="10" font-weight="700" fill="{green}">LIVE SYNC</text>
    <line x1="0" y1="42" x2="1000" y2="42" stroke="{border}" stroke-width="1.2"/>

    <!-- Left Panel: Animated YasiruIND Cyber Emblem -->
    <rect x="28" y="68" width="310" height="440" rx="14" fill="{panel}" stroke="{border}" stroke-width="1.2"/>
    <rect x="64" y="68" width="238" height="3" rx="1.5" fill="url(#hdrBar)"/>

    <!-- Radar / Orbital Backdrop -->
    <g transform="translate(183, 224)">
      <circle r="112" fill="none" stroke="{border}" stroke-width="1.2" stroke-dasharray="5 8"/>
      <circle r="92" fill="none" stroke="{accent}" stroke-width="1.4" stroke-dasharray="28 16 10 16" opacity="0.55">
        <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="18s" repeatCount="indefinite"/>
      </circle>
      <circle r="74" fill="none" stroke="{indigo}" stroke-width="1.2" opacity="0.45">
        <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="12s" repeatCount="indefinite"/>
      </circle>
      <g>
        <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="10s" repeatCount="indefinite"/>
        <circle cx="112" cy="0" r="4" fill="{accent}"/>
        <circle cx="-112" cy="0" r="3" fill="{green}"/>
      </g>

      <!-- Y Monogram -->
      <g class="bob">
        <circle r="62" fill="{bg}" stroke="{border}" stroke-width="1.5"/>
        <circle r="54" fill="#0044C2" opacity="0.14"/>
        <g transform="translate(-45, -49) scale(0.18)">
          <path d="{Y_PATH}" fill="url(#brandY)" stroke="#0044C2" stroke-width="18" stroke-linejoin="round" stroke-linecap="round"/>
        </g>
      </g>
    </g>

    <!-- Left Panel Text Info -->
    <text x="183" y="378" text-anchor="middle" font-family="'Segoe UI', -apple-system, Roboto, sans-serif" font-size="19" font-weight="800" fill="{title}">{escape(stats['name'])}</text>
    <text x="183" y="401" text-anchor="middle" font-family="'JetBrains Mono', Consolas, monospace" font-size="12" fill="{accent}">@{escape(stats['login'])}</text>

    <!-- Mini Palette Swatches (neofetch homage) -->
    <g transform="translate(107, 424)">
      <rect x="0" y="0" width="22" height="10" rx="3" fill="{accent}"/>
      <rect x="26" y="0" width="22" height="10" rx="3" fill="#0044C2"/>
      <rect x="52" y="0" width="22" height="10" rx="3" fill="{indigo}"/>
      <rect x="78" y="0" width="22" height="10" rx="3" fill="{purple}"/>
      <rect x="104" y="0" width="22" height="10" rx="3" fill="{green}"/>
      <rect x="130" y="0" width="22" height="10" rx="3" fill="{key}"/>
    </g>

    <rect x="54" y="454" width="258" height="32" rx="8" fill="{bg}" stroke="{border}" stroke-width="1"/>
    <text x="183" y="474" text-anchor="middle" font-family="'JetBrains Mono', Consolas, monospace" font-size="10.5" fill="{muted}">Synced: {escape(stats['updated'])}</text>

    <!-- Right Terminal Header -->
    <text x="372" y="86" class="mono" font-weight="700" fill="{accent}">{escape(stats['login'])}@github</text>
    <text x="592" y="86" class="cc">{"─" * 36}</text>
    <rect x="960" y="73" width="8" height="15" rx="1" fill="{accent}" class="cur"/>

{rows}

    <!-- Subtle Animated Footer Progress Sweep -->
    <rect x="0" y="534" width="1000" height="4" fill="{border}"/>
    <rect x="-240" y="534" width="240" height="4" fill="url(#hdrBar)">
      <animate attributeName="x" from="-240" to="1000" dur="5.2s" repeatCount="indefinite"/>
    </rect>
  </g>
  <rect x="0.75" y="0.75" width="998.5" height="536.5" rx="15.25" fill="none" stroke="{border}" stroke-width="1.5"/>
</svg>
"""


def main() -> None:
    stats = collect_stats()
    for theme in ("dark", "light"):
        out = ROOT / f"{theme}_mode.svg"
        out.write_text(build_terminal_svg(stats, theme), encoding="utf-8")
    print(f"Updated dark_mode.svg and light_mode.svg for @{stats['login']} ({stats['repos']} repos, {stats['stars']} stars).")


if __name__ == "__main__":
    main()
