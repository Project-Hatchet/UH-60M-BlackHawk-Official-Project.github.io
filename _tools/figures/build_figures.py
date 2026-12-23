"""Build UH-60M documentation figures from YAML.

The input format is deliberately independent of the Apache figure renderer.
Each YAML file describes SVG primitives in ``elements`` and optional numbered
callouts.  Generated files are written to ``_includes/figures``.
"""

from __future__ import annotations

import argparse
import html
import math
from pathlib import Path
from typing import Any

import yaml


ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "_data" / "figures"
OUTPUT = ROOT / "_includes" / "figures"
SVG_NS = "http://www.w3.org/2000/svg"
AMBER = "#ffb547"


def number(value: Any) -> str:
    value = float(value)
    if value.is_integer():
        return str(int(value))
    return f"{value:.2f}".rstrip("0").rstrip(".")


def attrs(values: dict[str, Any], ignored: set[str] = set()) -> str:
    result = []
    for key, value in values.items():
        if key in ignored or value is None:
            continue
        name = {"class_name": "class", "text_anchor": "text-anchor"}.get(key, key.replace("_", "-"))
        result.append(f' {name}="{html.escape(str(value), quote=True)}"')
    return "".join(result)


def element_svg(item: dict[str, Any]) -> str:
    kind = item.get("type")
    if not kind:
        raise ValueError("every element needs a type")

    ignored = {"type", "children", "text", "points"}
    if kind == "text":
        text = html.escape(str(item.get("text", "")))
        return f"<text{attrs(item, ignored)}>{text}</text>"
    if kind in {"g", "group"}:
        children = "".join(element_svg(child) for child in item.get("children", []))
        return f"<g{attrs(item, ignored)}>{children}</g>"
    if kind in {"polyline", "polygon"}:
        points = item.get("points", [])
        point_text = " ".join(f"{number(x)},{number(y)}" for x, y in points)
        return f"<{kind}{attrs(item, ignored)} points=\"{point_text}\"/>"
    if kind in {"rect", "circle", "ellipse", "line", "path"}:
        return f"<{kind}{attrs(item, ignored)}/>"
    raise ValueError(f"unsupported SVG element type: {kind}")


def assign_sides(callouts: list[dict[str, Any]], box: tuple[float, float, float, float]) -> None:
    x0, y0, x1, y1 = box
    for callout in callouts:
        side = callout.get("side")
        if side not in {"l", "r", "t", "b"}:
            distances = {
                "l": callout["x"] - x0,
                "r": x1 - callout["x"],
                "t": callout["y"] - y0,
                "b": y1 - callout["y"],
            }
            side = min(distances, key=distances.get)
        callout["_side"] = side


def place(items: list[dict[str, Any]], low: float, high: float, gap: float) -> None:
    items.sort(key=lambda item: item["_target"])
    positions = [item["_target"] for item in items]
    for _ in range(300):
        moved = False
        for index in range(1, len(positions)):
            if positions[index] - positions[index - 1] < gap:
                delta = (gap - positions[index] + positions[index - 1]) / 2
                positions[index - 1] -= delta
                positions[index] += delta
                moved = True
        positions = [min(max(position, low), high) for position in positions]
        if not moved:
            break
    for item, position in zip(items, positions):
        item["_position"] = position


def callout_layers(
    callouts: list[dict[str, Any]],
    box: tuple[float, float, float, float],
    gutter: float,
) -> tuple[str, str]:
    x0, y0, x1, y1 = box
    sides = {side: [] for side in "lrtb"}
    for callout in callouts:
        callout["_target"] = callout["y"] if callout["_side"] in "lr" else callout["x"]
        sides[callout["_side"]].append(callout)

    place(sides["l"], y0, y1, 58)
    place(sides["r"], y0, y1, 58)
    place(sides["t"], x0, x1, 64)
    place(sides["b"], x0, x1, 64)

    lines = []
    markers = []
    for callout in callouts:
        side = callout["_side"]
        position = callout["_position"]
        tx, ty = callout["x"], callout["y"]
        stub = 34
        if side == "l":
            bx, by = x0 - gutter, position
            points = [(bx + 26, by), (tx - stub - 18, by), (tx - stub, ty), (tx, ty)]
        elif side == "r":
            bx, by = x1 + gutter, position
            points = [(bx - 26, by), (tx + stub + 18, by), (tx + stub, ty), (tx, ty)]
        elif side == "t":
            bx, by = position, y0 - gutter
            points = [(bx, by + 26), (bx, ty - stub - 18), (tx, ty - stub), (tx, ty)]
        else:
            bx, by = position, y1 + gutter
            points = [(bx, by - 26), (bx, ty + stub + 18), (tx, ty + stub), (tx, ty)]
        if (side in "lr" and math.isclose(by, ty)) or (side in "tb" and math.isclose(bx, tx)):
            points = [points[0], points[-1]]
        path = "M" + " L".join(f"{number(x)} {number(y)}" for x, y in points)
        n = html.escape(str(callout["n"]))
        lines.append(
            f'<g class="co" data-n="{n}"><path d="{path}" fill="none" '
            'stroke="#000" stroke-opacity=".6" stroke-width="8" stroke-linejoin="round"/>'
            f'<path class="co-line" d="{path}" fill="none" stroke="{AMBER}" '
            'stroke-width="3" stroke-linejoin="round"/></g>'
        )
        markers.append(
            f'<g class="co" data-n="{n}"><circle cx="{number(tx)}" cy="{number(ty)}" '
            f'r="6.5" fill="{AMBER}" stroke="#000" stroke-width="2.5"/>'
            f'<circle cx="{number(bx)}" cy="{number(by)}" r="25" fill="{AMBER}" '
            f'stroke="#000" stroke-width="3"/>'
            f'<text x="{number(bx)}" y="{number(by + 9)}" fill="#111" '
            f'font-family="IBM Plex Sans, sans-serif" font-weight="700" font-size="26" '
            f'text-anchor="middle">{n}</text></g>'
        )
    return "\n".join(lines), "\n".join(markers)


def build(spec: dict[str, Any], figure_id: str) -> str:
    view_box = spec.get("viewBox", spec.get("viewbox"))
    if not isinstance(view_box, list) or len(view_box) != 4:
        raise ValueError("viewBox must contain [x, y, width, height]")
    x0, y0, width, height = (float(value) for value in view_box)
    box = (x0, y0, x0 + width, y0 + height)
    callouts = [dict(callout) for callout in spec.get("callouts", [])]
    for callout in callouts:
        if not {"n", "x", "y", "label"} <= callout.keys():
            raise ValueError("each callout needs n, x, y, and label")
        callout["x"] = float(callout["x"])
        callout["y"] = float(callout["y"])
    assign_sides(callouts, box)
    gutter = float(spec.get("gutter", 80))
    lines, markers = callout_layers(callouts, box, gutter)
    left = x0 - gutter - 30 if any(c["_side"] == "l" for c in callouts) else x0
    right = x0 + width + gutter + 30 if any(c["_side"] == "r" for c in callouts) else x0 + width
    top = y0 - gutter - 30 if any(c["_side"] == "t" for c in callouts) else y0
    bottom = y0 + height + gutter + 30 if any(c["_side"] == "b" for c in callouts) else y0 + height
    content = "\n".join(element_svg(item) for item in spec.get("elements", []))
    title = html.escape(str(spec.get("title", figure_id)), quote=True)
    return (
        f'<svg class="fig-svg" xmlns="{SVG_NS}" viewBox="'
        f'{" ".join(number(value) for value in (left, top, right - left, bottom - top))}" '
        f'role="img" aria-label="{title}">\n'
        f"{lines}\n{content}\n{markers}\n</svg>\n"
    )


def main(selected: set[str]) -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for source in sorted(DATA.glob("*.yml")):
        figure_id = source.stem
        if selected and figure_id not in selected:
            continue
        spec = yaml.safe_load(source.read_text(encoding="utf-8")) or {}
        if "elements" not in spec:
            print(f"skip {figure_id}: no elements section")
            continue
        output = OUTPUT / f"{figure_id}.svg"
        output.write_text(build(spec, figure_id), encoding="utf-8")
        print(f"figure {figure_id}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("figures", nargs="*", help="figure IDs to build; defaults to all YAML figures")
    args = parser.parse_args()
    main(set(args.figures))
