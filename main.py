import os

LINE = (
    "Mayo outsides of two 1cm sourdough slices, fill edge-to-edge with 60g "
    "grated cheddar-gruyere, medium-low dry skillet 4 min, flip onto a "
    "pinch of cheese for a lacy crust, 3 min more; rest 1 min."
)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
