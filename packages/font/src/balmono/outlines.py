"""Redraw one weight of a glyph on another weight's points, so the two can interpolate."""

import math
from itertools import pairwise

from fontTools.pens.basePen import decomposeQuadraticSegment
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont

type Point = tuple[float, float]
type Segment = tuple[Point, ...]  # Two points for a line, three for a quadratic curve.
type Contour = list[Segment]
type Node = tuple[Point, Point, Point, float]  # Position, direction in, direction out, place on the contour.

CANDIDATES_PER_SEGMENT = 2
STARTS = 2
SAMPLES = 24
CORNER = 0.94  # Cosine of the turn above which a node counts as smooth.
POSITION_WEIGHT = 20
CORNER_MISMATCH = 0.5
SKIPPED_CORNER = 2.0


def read_contours(font: TTFont, glyph: str) -> list[Contour]:
    glyphs = font.getGlyphSet()
    pen = DecomposingRecordingPen(glyphs)
    glyphs[glyph].draw(pen)
    contours: list[Contour] = []
    contour: Contour = []
    start = position = (0, 0)
    for operator, points in pen.value:
        if operator == "moveTo":
            start = position = points[0]
        elif operator == "lineTo":
            if points[0] != position:
                contour.append((position, points[0]))
            position = points[0]
        elif operator == "qCurveTo":
            if points[-1] is None:
                # No on-curve points at all: start halfway between the last and the first.
                first, last = points[0], points[-2]
                start = position = ((last[0] + first[0]) / 2, (last[1] + first[1]) / 2)
                points = (*points[:-1], start)
            for control, end in decomposeQuadraticSegment(points):
                contour.append((position, control, end))
                position = end
        elif operator == "closePath":
            if position != start:
                contour.append((position, start))
            contours.append(contour)
            contour = []
    return contours


def point_at(segment: Segment, t: float) -> Point:
    if len(segment) == 2:
        (ax, ay), (bx, by) = segment
        return ax + (bx - ax) * t, ay + (by - ay) * t
    (ax, ay), (bx, by), (cx, cy) = segment
    a, b, c = (1 - t) ** 2, 2 * t * (1 - t), t * t
    return a * ax + b * bx + c * cx, a * ay + b * by + c * cy


def direction_at(segment: Segment, t: float) -> Point:
    if len(segment) == 2:
        (ax, ay), (bx, by) = segment
        dx, dy = bx - ax, by - ay
    else:
        (ax, ay), (bx, by), (cx, cy) = segment
        dx, dy = (1 - t) * (bx - ax) + t * (cx - bx), (1 - t) * (by - ay) + t * (cy - by)
    length = math.hypot(dx, dy)
    return (dx / length, dy / length) if length else (0.0, 0.0)


def nodes(contour: Contour, per_segment: int) -> list[Node]:
    """Points along the contour, positioned relative to its bounding box."""
    xs, ys = zip(*(point for segment in contour for point in segment))
    left, bottom = min(xs), min(ys)
    width, height = max(max(xs) - left, 1), max(max(ys) - bottom, 1)
    result = []
    for index, segment in enumerate(contour):
        for step in range(per_segment):
            t = step / per_segment
            x, y = point_at(segment, t)
            outgoing = direction_at(segment, t)
            incoming = outgoing if step else direction_at(contour[index - 1], 1)
            result.append((((x - left) / width, (y - bottom) / height), incoming, outgoing, index + t))
    return result


def is_corner(node: Node) -> bool:
    _, (ax, ay), (bx, by), _ = node
    return ax * bx + ay * by < CORNER


def squared_distance(first: Point, second: Point) -> float:
    return (first[0] - second[0]) ** 2 + (first[1] - second[1]) ** 2


def match_nodes(source: Contour, target: Contour) -> list[float]:
    """Find where each source node falls on the target contour, keeping their order."""
    candidates = nodes(target, CANDIDATES_PER_SEGMENT)
    count = len(candidates)
    corners = [is_corner(candidate) for candidate in candidates]
    costs = []
    for node in nodes(source, 1):
        position, incoming, outgoing, _ = node
        corner = is_corner(node)
        costs.append(
            [
                squared_distance(position, other[0]) * POSITION_WEIGHT
                + squared_distance(incoming, other[1])
                + squared_distance(outgoing, other[2])
                + (CORNER_MISMATCH if corner != other_corner else 0)
                for other, other_corner in zip(candidates, corners)
            ]
        )

    best_cost, best_path = math.inf, []
    for start in sorted(range(count), key=costs[0].__getitem__)[:STARTS]:
        order = [(start + offset) % count for offset in range(count)]
        skips = [SKIPPED_CORNER if corners[index] else 0 for index in order]
        totals = [costs[0][start]] + [math.inf] * (count - 1)
        previous = []
        for row in costs[1:]:
            # Reach each candidate from any earlier one, paying for the corners in between.
            reached, origins = [math.inf] * count, [0] * count
            cheapest, origin = math.inf, 0
            for offset in range(1, count):
                if offset > 1:
                    cheapest += skips[offset - 1]
                if totals[offset - 1] < cheapest:
                    cheapest, origin = totals[offset - 1], offset - 1
                reached[offset], origins[offset] = cheapest + row[order[offset]], origin
            totals = reached
            previous.append(origins)
        remaining = 0.0
        for offset in range(count - 1, -1, -1):
            if totals[offset] + remaining < best_cost:
                best_cost = totals[offset] + remaining
                best_path = [offset]
                for origins in reversed(previous):
                    best_path.append(origins[best_path[-1]])
                best_path = [order[item] for item in reversed(best_path)]
            remaining += skips[offset]
    if not best_path:
        raise ValueError("contour has too few points to match")
    return [candidates[index][3] for index in best_path]


def sample(contour: Contour, start: float, end: float) -> list[Point]:
    """Points from one place on the contour to another, always including the nodes between."""
    if end <= start:
        end += len(contour)
    places = {start + (end - start) * step / SAMPLES for step in range(SAMPLES + 1)}
    places.update(range(math.ceil(start), math.floor(end) + 1))
    return [point_at(contour[int(place) % len(contour)], place % 1) for place in sorted(places)]


def fit_curve(points: list[Point]) -> Segment:
    """The least-squares quadratic curve through the first and last points."""
    lengths = [0.0]
    for first, second in pairwise(points):
        lengths.append(lengths[-1] + math.dist(first, second))
    (ax, ay), (bx, by) = points[0], points[-1]
    x = y = total = 0.0
    for (px, py), length in zip(points, lengths):
        t = length / lengths[-1]
        weight = 2 * t * (1 - t)
        x += weight * (px - (1 - t) ** 2 * ax - t * t * bx)
        y += weight * (py - (1 - t) ** 2 * ay - t * t * by)
        total += weight * weight
    return points[0], (x / total, y / total), points[-1]


def fit_contour(source: Contour, target: Contour) -> Contour:
    places = match_nodes(source, target)
    result = []
    for segment, start, end in zip(source, places, places[1:] + places[:1]):
        points = sample(target, start, end)
        result.append((points[0], points[-1]) if len(segment) == 2 else fit_curve(points))
    return result


def fit_contours(source: list[Contour], target: list[Contour]) -> list[Contour]:
    if len(source) != len(target):
        raise ValueError(f"glyphs have different numbers of contours: {len(source)} and {len(target)}")
    return [fit_contour(first, second) for first, second in zip(source, target)]
