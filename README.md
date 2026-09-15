@'
# GestureDraw

Draw on your webcam feed using hand gestures, move and scale what you draw, and snap wobbly sketches into perfect geometric shapes — all with two hands.

## Features

- ✏️ **Draw** with your right index finger
- ✋ **Move** the drawing by pinching with your right hand
- 🔍 **Scale** the drawing with two hands (pinch + distance)
- 🔷 **Perfect shapes** — Circle, Square, Rectangle, Triangle, Oval, Pentagon, Hexagon, Octagon, Rhombus, Trapezoid
- 🎨 **Paint-style toolbar** — colors, brush sizes, pen, highlighter, eraser, fill, undo/redo, save
- 🖐️ **Open palm** clears the canvas
- 👌 **OK sign** confirms / snaps shapes
- 🧠 **Smoothing + debouncing** for stable detection

## Gesture Cheat Sheet

| Gesture | Hand | Action |
|---|---|---|
| Index only | Right | Draw |
| Thumb + index pinch | Right | Move drawing |
| Index only | Left | Pointer (hovers toolbar) |
| 👌 OK sign | Right / Left | Click hovered tool |
| 👌 OK sign (off toolbar) | Left | Snap last stroke to perfect shape |
| Both hands in pinch pose | Both | Two-hand scale |
| Open palm | Right | Clear canvas |
| Fist | Any | No action |

## Project structure
gesture_draw/
├── main.py # Entry point
├── requirements.txt
├── README.md
├── config/
│ └── settings.py # All tunables
├── src/
│ ├── core/
│ │ ├── hand_tracker.py # MediaPipe wrapper
│ │ ├── gesture_recognizer.py
│ │ └── smoother.py
│ ├── canvas/
│ │ ├── drawing_canvas.py
│ │ ├── object_transform.py
│ │ ├── shape_snap.py
│ │ └── flood_fill.py
│ ├── ui/
│ │ ├── overlay.py
│ │ └── toolbar.py
│ └── utils/
│ └── geometry.py
├── assets/
│ ├── icons/
│ └── demo/
└── tests/