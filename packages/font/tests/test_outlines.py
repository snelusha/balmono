import math

import pytest
from fontTools.ttLib import TTFont

from balmono.config import CONFIG
from balmono.outlines import Contour, fit_contours, read_contours
from balmono.source import validate_depth_sources, validate_source

MAX_ERROR = 2.5


def trace(contour: Contour, steps: int) -> list[tuple[float, float]]:
    points = []
    for segment in contour:
        for step in range(steps):
            t = step / steps
            if len(segment) == 2:
                weights = (1 - t, t)
            else:
                weights = ((1 - t) ** 2, 2 * t * (1 - t), t * t)
            points.append(tuple(sum(weight * point[axis] for weight, point in zip(weights, segment)) for axis in (0, 1)))
    return points


def distance(point: tuple[float, float], start: tuple[float, float], end: tuple[float, float]) -> float:
    dx, dy = end[0] - start[0], end[1] - start[1]
    length = dx * dx + dy * dy
    t = max(0, min(1, ((point[0] - start[0]) * dx + (point[1] - start[1]) * dy) / length)) if length else 0
    return math.dist(point, (start[0] + t * dx, start[1] + t * dy))


def error(first: Contour, second: Contour) -> float:
    """The largest gap between two contours, measured in both directions."""
    gaps = []
    for contour, other in ((first, second), (second, first)):
        outline = trace(other, 6)
        lines = list(zip(outline, outline[1:] + outline[:1]))
        gaps.extend(min(distance(point, start, end) for start, end in lines) for point in trace(contour, 2))
    return max(gaps)


@pytest.fixture(scope="module")
def regular() -> TTFont:
    return validate_source(CONFIG)


def test_contours_without_on_curve_points_stay_separate(regular: TTFont) -> None:
    # The counter and the dot of "0" have no on-curve start point.
    contours = read_contours(regular, regular.getBestCmap()[ord("0")])
    boxes = [(min(x for x, _ in points), max(x for x, _ in points)) for points in (trace(contour, 6) for contour in contours)]
    assert len(contours) == 3
    assert boxes[0][0] < boxes[1][0] < boxes[2][0]
    assert boxes[2][1] < boxes[1][1] < boxes[0][1]


@pytest.mark.parametrize("role", CONFIG.depth_sources)
def test_fitted_weights_keep_regular_structure_and_their_own_shape(regular: TTFont, role: str) -> None:
    weight = validate_depth_sources(CONFIG)[role]
    for codepoint in range(33, 127):
        source = read_contours(regular, regular.getBestCmap()[codepoint])
        target = read_contours(weight, weight.getBestCmap()[codepoint])
        fitted = fit_contours(source, target)
        assert [[len(segment) for segment in contour] for contour in fitted] == [[len(segment) for segment in contour] for contour in source]
        assert max(map(error, fitted, target)) < MAX_ERROR, chr(codepoint)


def test_fitting_rejects_different_contour_counts(regular: TTFont) -> None:
    cmap = regular.getBestCmap()
    with pytest.raises(ValueError, match="contours"):
        fit_contours(read_contours(regular, cmap[ord("o")]), read_contours(regular, cmap[ord("l")]))
