"""Regenerate the profile's tech stack and learning grids with self-contained logos."""

from base64 import b64encode
from dataclasses import dataclass
from html import escape
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets"
ICONS = ASSETS / "icons"
BLUE = "#3B82F6"
GREEN = "#10B981"

NEURAL = """<path d="m6 6 6 6m0 0 6-6m-6 6-6 6m6-6 6 6"/>
<circle cx="12" cy="12" r="3"/><circle cx="5" cy="5" r="2.6"/>
<circle cx="19" cy="5" r="2.6"/><circle cx="5" cy="19" r="2.6"/><circle cx="19" cy="19" r="2.6"/>"""
LAYERS = """<path d="m12 2 10 5.5-10 5.5L2 7.5 12 2Zm-10 10 10 5.5 10-5.5M2 16.5 12 22l10-5.5"/>"""
CONTINUOUS = """<path d="M12 12c-2.6-2.9-4.2-5-6.4-5a5 5 0 1 0 0 10c2.2 0 3.8-2.1 6.4-5s4.2-5 6.4-5a5 5 0 1 1 0 10c-2.2 0-3.8-2.1-6.4-5Z"/>"""
SYMBOLS = {
    "neural": (GREEN, NEURAL),
    "layers": (BLUE, LAYERS),
    "architecture": (GREEN, LAYERS),
    "continuous": (BLUE, CONTINUOUS),
}


@dataclass(frozen=True)
class Card:
    label: str
    mark: str
    lines: tuple[str, ...] = ()
    learning: bool = False

    @property
    def is_logo(self):
        return self.mark.endswith((".svg", ".png"))


STACK = (
    Card("Java", "java.svg"),
    Card("Spring Boot", "spring-boot.svg"),
    Card("PostgreSQL", "postgresql.svg"),
    Card("Docker", "docker.svg"),
    Card("Git", "git.svg"),
    Card("GitHub Actions", "github-actions.svg", learning=True),
    Card("AWS", "aws.svg", learning=True),
    Card("React", "react.svg"),
    Card("TypeScript", "typescript.svg"),
    Card("Linux", "linux.svg"),
    Card("AI Engineering", "neural", ("AI", "Engineering")),
    Card("Software Engineering", "layers", ("Software", "Engineering")),
)
LEARNING = (
    Card("Spring Security", "spring-security.svg"),
    Card("JUnit", "junit.svg"),
    Card("Mockito", "mockito.png"),
    Card("CI/CD", "continuous"),
    Card("Software Architecture", "architecture"),
)


def icon(card, x, y, size):
    if card.is_logo:
        mime = "image/png" if card.mark.endswith(".png") else "image/svg+xml"
        content = b64encode((ICONS / card.mark).read_bytes()).decode("ascii")
        return f'<image x="{x:g}" y="{y:g}" width="{size}" height="{size}" href="data:{mime};base64,{content}"/>'
    color, shape = SYMBOLS[card.mark]
    return (
        f'<g transform="translate({x:g} {y:g}) scale({size / 24:g})" fill="none" stroke="{color}" '
        f'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{shape}</g>'
    )


def render_card(card, width, height, font_size, mobile):
    icon_size = 30 if mobile else 26 if height == 48 else 20
    if card.mark == "mockito.png":
        icon_size += 10
    icon_left = 14 if mobile else 13
    name_size = font_size - 1.7 if card.label == "GitHub Actions" else font_size
    name_x = icon_left + icon_size + (10 if mobile else 9)
    result = [
        f'<rect x=".5" y=".5" width="{width - 1:g}" height="{height - 1}" rx="8" fill="#10151C" stroke="#30363D"/>',
        icon(card, icon_left, (height - icon_size) / 2, icon_size),
    ]
    lines = card.lines or (card.label,)
    if mobile and card.label == "Software Architecture":
        lines = ("Software", "Architecture")
    if mobile and card.label == "AI Engineering":
        lines = (card.label,)
    if card.learning:
        lines = (*lines, "Learning")

    baseline = height / 2 + name_size * .34 - (len(lines) - 1) * name_size * .59
    for index, line in enumerate(lines):
        auxiliary = card.learning and index == len(lines) - 1
        fill = "#8B949E" if auxiliary else "#F0F6FC"
        size = name_size - 3 if auxiliary else name_size
        y = baseline + index * name_size * 1.18
        result.append(f'<text x="{name_x}" y="{y:g}" fill="{fill}" font-size="{size:g}">{escape(line)}</text>')
    return result


def render_grid(title, cards, widths, gap, height, font_size, mobile):
    columns = len(widths)
    grid_width = sum(widths) + gap * (columns - 1)
    rows = (len(cards) + columns - 1) // columns
    grid_height = rows * height + (rows - 1) * gap
    description = ", ".join(card.label + (" (learning)" if card.learning else "") for card in cards)
    result = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{grid_width:g}" height="{grid_height}" viewBox="0 0 {grid_width:g} {grid_height}" role="img" aria-labelledby="title desc">',
        f'  <title id="title">{title}</title>',
        f'  <desc id="desc">{description}</desc>',
        """  <g font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif" font-weight="500">""",
    ]
    for index, card in enumerate(cards):
        row, column = divmod(index, columns)
        x, y = sum(widths[:column]) + column * gap, row * (height + gap)
        result.append(f'    <g transform="translate({x:g} {y})">')
        result.extend(f"      {element}" for element in render_card(card, widths[column], height, font_size, mobile))
        result.append("    </g>")
    return "\n".join([*result, "  </g>", "</svg>", ""])


def main():
    for folder, title, cards, widths, gap, height in (
        ("stack", "Tech Stack", STACK, [(840 - 5 * 8) / 6] * 6, 8, 48),
        ("learning", "Currently learning", LEARNING, [172, 112, 118, 116, 274], 12, 40),
    ):
        output = ASSETS / folder
        output.mkdir(exist_ok=True)
        desktop = render_grid(title, cards, widths, gap, height, 13.5, False)
        mobile = render_grid(title, cards, [216, 216], 8, 50, 18, True)
        (output / "desktop.svg").write_text(desktop, encoding="utf-8")
        (output / "mobile.svg").write_text(mobile, encoding="utf-8")


if __name__ == "__main__":
    main()
