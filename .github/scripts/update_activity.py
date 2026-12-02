"""Render the profile's SVGs from public GitHub data using Python's standard library."""

import json
import os
import re
from collections import Counter
from datetime import date
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from typing import NamedTuple
from urllib.parse import quote
from urllib.request import Request, urlopen

LOGIN = "rocharichard061"
OUTPUT = Path(__file__).resolve().parents[2] / "assets" / "animations"
PALETTE = ("#18181B", "#1E3A5F", "#24558E", "#306CD2", "#3B82F6")
LANGUAGE_COLORS = ("#3B82F6", "#10B981", "#8BB6FE", "#A1A1AA", "#71717A", "#52525B")


class Day(NamedTuple):
    date: date
    count: int
    level: int


class CalendarParser(HTMLParser):
    """Join public calendar cells to the accessible contribution counts in their tooltips."""

    def __init__(self):
        super().__init__()
        self.cells = {}
        self.tooltips = {}
        self.tooltip = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "td" and "ContributionCalendar-day" in attrs.get("class", "").split():
            self.cells[attrs["id"]] = date.fromisoformat(attrs["data-date"]), int(attrs["data-level"])
        if tag == "tool-tip":
            self.tooltip = attrs.get("for")
            self.tooltips[self.tooltip] = ""

    def handle_data(self, data):
        if self.tooltip:
            self.tooltips[self.tooltip] += data

    def handle_endtag(self, tag):
        if tag == "tool-tip":
            self.tooltip = None

    def days(self):
        days = []
        for key, (day, level) in self.cells.items():
            tooltip = self.tooltips.get(key, "").strip()
            match = re.match(r"^(No|[\d,]+) contributions? on ", tooltip)
            if not match or not 0 <= level < len(PALETTE):
                raise ValueError(f"Unexpected public contribution data for {day}")
            count = 0 if match[1] == "No" else int(match[1].replace(",", ""))
            days.append(Day(day, count, level))

        days.sort()
        if not 350 <= len(days) <= 380 or (days[-1].date - days[0].date).days != len(days) - 1:
            raise ValueError("GitHub did not return a complete public contribution calendar")
        return days


def fetch(url, headers=None):
    request = Request(url, headers={"User-Agent": f"{LOGIN}-profile-activity", **(headers or {})})
    with urlopen(request, timeout=25) as response:
        return response.read().decode("utf-8")


def public_calendar():
    parser = CalendarParser()
    parser.feed(fetch(f"https://github.com/users/{LOGIN}/contributions", {"Accept-Language": "en-US"}))
    parser.close()
    return parser.days()


def github_api(path):
    headers = {"Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return json.loads(fetch(f"https://api.github.com/{path}", headers))


def project_languages():
    totals = Counter()
    page = 1
    while True:
        repos = github_api(f"users/{LOGIN}/repos?type=owner&per_page=100&page={page}")
        for repo in repos:
            if repo["private"] or repo["fork"] or repo["archived"] or repo["name"].casefold() == LOGIN:
                continue
            name = quote(repo["name"], safe="")
            totals.update(github_api(f"repos/{LOGIN}/{name}/languages"))
        if len(repos) < 100:
            return totals
        page += 1


def svg(height, title, description, body, style=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="840" height="{height}" viewBox="0 0 840 {height}" role="img" aria-labelledby="title desc">
  <title id="title">{escape(title)}</title>
  <desc id="desc">{escape(description)}</desc>
  <style>
    text {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; fill: #FAFAFA; }}
    .muted {{ fill: #A1A1AA; }}
    @media (max-width: 560px) {{
      .heading {{ font-size: 34px; }}
      .subheading {{ font-size: 25px; }}
      .language {{ font-size: 25px; }}
      .month {{ font-size: 17px; }}
    }}
{style}  </style>
  <rect x=".5" y=".5" width="839" height="{height - 1}" rx="16" fill="#09090B" stroke="#27272A"/>
{chr(10).join("  " + element for element in body)}
</svg>
'''


def week_cells(days):
    first = days[0].date
    offset = (first.weekday() + 1) % 7
    return [(day, *divmod((day.date - first).days + offset, 7)) for day in days]


def calendar_svg(days, cells):
    total = sum(day.count for day in days)
    active = sum(day.count > 0 for day in days[-30:])
    contributions = f"{total:,} contribution{'s' if total != 1 else ''} in the past year"
    recent = f"{active} active day{'s' if active != 1 else ''} in the last 30 days"
    start = days[0].date.isoformat()
    end = days[-1].date.isoformat()
    date_range = f"{start} to {end}"
    body = [
        f'<text class="heading" x="31" y="44" font-size="25" font-weight="650">{contributions}</text>',
        f'<text class="muted subheading" x="32" y="78" font-size="17">{recent}</text>',
    ]
    last_column = -4
    for day, column, row in cells:
        x = 32 + column * 14.5
        y = 112 + row * 14
        if (day == days[0] or day.date.day == 1) and column - last_column >= 4:
            month = day.date.strftime("%b")
            body.append(f'<text class="muted month" x="{x:g}" y="103" font-size="13">{month}</text>')
            last_column = column
        body.append(f'<rect x="{x:g}" y="{y}" width="10" height="10" rx="2" fill="{PALETTE[day.level]}"/>')
    body.append(f'<text class="muted" x="32" y="234" font-size="15">{date_range}</text>')
    for i, color in enumerate(PALETTE):
        body.append(f'<rect x="{694 + i * 15}" y="225" width="10" height="10" rx="2" fill="{color}"/>')
    body.append('<text class="muted" x="683" y="235" font-size="13" text-anchor="end">Less</text>')
    body.append('<text class="muted" x="807" y="235" font-size="13" text-anchor="end">More</text>')
    return svg(254, "Public GitHub contributions", f"{contributions}. {recent}. {date_range}.", body)


def languages_svg(totals):
    body = ['<text class="heading" x="31" y="42" font-size="25" font-weight="650">Languages in public projects</text>']
    total = totals.total()
    if not total:
        body.append('<text class="muted" x="32" y="84" font-size="18">No language data available.</text>')
        return svg(118, "Languages in public projects", "No language data available.", body)

    languages = sorted(totals.items(), key=lambda item: (-item[1], item[0]))
    if len(languages) > 6:
        languages = languages[:5] + [("Other", sum(count for _, count in languages[5:]))]
    shares = [f"{name} {count / total:.1%}" for name, count in languages]
    body.append('<text class="muted subheading" x="32" y="78" font-size="17">Share of source bytes measured by GitHub</text>')
    for index, ((name, count), color) in enumerate(zip(languages, LANGUAGE_COLORS)):
        y = 93 + index * 33
        bar_width = 438 * count / total
        body.extend((
            f'<text class="language" x="32" y="{y + 13}" font-size="17">{escape(name)}</text>',
            f'<rect x="284" y="{y + 3}" width="438" height="7" rx="3.5" fill="#18181B"/>',
            f'<rect x="284" y="{y + 3}" width="{bar_width:.2f}" height="7" rx="3.5" fill="{color}"/>',
            f'<text class="muted language" x="808" y="{y + 13}" font-size="17" text-anchor="end">{count / total:.1%}</text>',
        ))
    return svg(110 + len(languages) * 33, "Languages in public projects", ", ".join(shares), body)


def three_dimensional_svg(cells):
    highest = max(day.count for day, _, _ in cells) or 1
    body = [
        '<text class="heading" x="31" y="43" font-size="25" font-weight="650">A year of contributions in 3D</text>',
        '<text class="muted subheading" x="32" y="78" font-size="17">Height represents daily contributions</text>',
    ]
    for day, column, row in sorted(cells, key=lambda cell: (cell[2], cell[1])):
        x, y = 57 + column * 14 - row * 4, 132 + row * 12
        height = round(42 * day.count / highest)
        top = y - height
        if day.count:
            body.append(f'<path d="M{x - 3} {top + 6}h9v{height}h-9z" fill="#24558E"/>')
            body.append(f'<path d="M{x + 6} {top + 6}l3-6v{height}l-3 6z" fill="#1E3A5F"/>')
        body.append(f'<path d="M{x} {top}h9l-3 6h-9z" fill="{PALETTE[day.level]}"/>')
    return svg(235, "3D GitHub contribution calendar", "Column height represents contribution count for each day.", body)


def snake_svg(cells):
    width = 22
    first_column = cells[-1][1] - width + 1
    body = [
        '<text class="heading" x="31" y="43" font-size="25" font-weight="650">Contribution snake</text>',
        '<text class="muted subheading" x="32" y="78" font-size="17">The last 22 weeks of public activity</text>',
    ]
    for day, column, row in cells:
        if column >= first_column:
            x, y = 39 + (column - first_column) * 35, 91 + row * 19
            body.append(f'<rect x="{x - 6}" y="{y - 6}" width="12" height="12" rx="2" fill="{PALETTE[day.level]}"/>')

    # A serpentine path visits every calendar column without crossing its own track.
    points = []
    for column in range(width):
        x = 39 + column * 35
        points.extend(((x, 91), (x, 205)) if column % 2 == 0 else ((x, 205), (x, 91)))
    path = "M" + "L".join(f"{x} {y}" for x, y in points)
    body.append(f'<path class="snake" d="{path}" pathLength="1000" fill="none" stroke="#10B981" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="29 1000" stroke-dashoffset="0"/>')
    style = """
    @media (prefers-reduced-motion: no-preference) {
      .snake { animation: travel 4.8s linear forwards; }
    }
    @keyframes travel { to { stroke-dashoffset: -971; } }
    """
    return svg(228, "Contribution snake", "A green snake travels through the last 22 weeks of the public calendar.", body, style)


def main():
    days = public_calendar()
    totals = project_languages()
    cells = week_cells(days)
    images = {
        "contributions.svg": calendar_svg(days, cells),
        "languages.svg": languages_svg(totals),
        "contributions-3d.svg": three_dimensional_svg(cells),
        "snake.svg": snake_svg(cells),
    }
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for filename, image in images.items():
        (OUTPUT / filename).write_text(image, encoding="utf-8")


if __name__ == "__main__":
    main()
