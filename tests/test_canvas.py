import math

import numpy as np

from config import settings
from src.canvas.drawing_canvas import DrawingCanvas
from src.canvas.flood_fill import flood_fill
from src.canvas.shape_snap import detect_shape, draw_shape
from src.core.smoother import GestureDebouncer


def draw_stroke(canvas, points):
    for p in points:
        canvas.start_or_continue(p)
    canvas.lift_pen()


def square_outline(x0, y0, size, step=5):
    pts = []
    for x in range(x0, x0 + size, step):
        pts.append((x, y0))
    for y in range(y0, y0 + size, step):
        pts.append((x0 + size, y))
    for x in range(x0 + size, x0, -step):
        pts.append((x, y0 + size))
    for y in range(y0 + size, y0 - 1, -step):
        pts.append((x0, y))
    return pts


def test_undo_redo_stroke():
    c = DrawingCanvas(200, 200)
    draw_stroke(c, [(10, 10), (100, 100)])
    assert c.layer.any()
    assert c.undo()
    assert not c.layer.any()
    assert c.redo()
    assert c.layer.any()


def test_black_ink_is_visible():
    c = DrawingCanvas(200, 200)
    c.color = settings.PALETTE[0]  # "black"
    draw_stroke(c, [(10, 10), (100, 100)])
    assert c.layer.any(), "black strokes must not be identical to the empty background"


def test_fill_survives_undo_of_later_stroke():
    c = DrawingCanvas(200, 200)
    draw_stroke(c, square_outline(50, 50, 80))
    c.color = (0, 0, 255)
    c.fill_at((90, 90))
    assert tuple(c.layer[90, 90]) == (0, 0, 255)
    draw_stroke(c, [(5, 190), (190, 190)])
    c.undo()  # undo the extra stroke - fill must remain
    assert tuple(c.layer[90, 90]) == (0, 0, 255)
    c.undo()  # undo the fill itself
    assert tuple(c.layer[90, 90]) == (0, 0, 0)


def test_flood_fill_stops_at_dark_outline():
    layer = np.zeros((100, 100, 3), np.uint8)
    layer[20, 10:90] = (5, 5, 5)
    layer[80, 10:90] = (5, 5, 5)
    layer[20:81, 10] = (5, 5, 5)
    layer[20:81, 90] = (5, 5, 5)
    assert flood_fill(layer, (50, 50), (255, 0, 0))
    assert tuple(layer[50, 50]) == (255, 0, 0)
    assert tuple(layer[5, 5]) == (0, 0, 0), "fill leaked outside the outline"


def test_circle_is_detected_and_snapped_shape_survives_undo():
    pts = [(int(100 + 60 * math.cos(t / 40 * 2 * math.pi)),
            int(100 + 60 * math.sin(t / 40 * 2 * math.pi))) for t in range(41)]
    name, params = detect_shape(pts)
    assert name == "Circle"

    c = DrawingCanvas(200, 200)
    draw_stroke(c, pts)
    c.replace_last_stroke_with_shape(name, params, draw_shape)
    draw_stroke(c, [(5, 195), (60, 195)])
    c.undo()  # removing the later stroke must keep the snapped circle
    assert c.layer.any()
    c.undo()  # now the circle goes
    assert not c.layer.any()


def test_debouncer_requires_stable_frames():
    d = GestureDebouncer(required_frames=3)
    assert d.update("draw") is None
    assert d.update("draw") is None
    assert d.update("draw") == "draw"
