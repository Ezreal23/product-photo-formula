import os

ENTRY = """FORMULA (swap slots only): Studio e-commerce photo of [PRODUCT: name + colour/material], centred on [BACKGROUND: matte white seamless backdrop], [LIGHTING: large softbox upper-left, soft fill, contact shadow], [ANGLE: eye-level three-quarter], [LENS: 85mm, f/8, tack-sharp], [STYLE: clean minimal premium catalogue], true colour, label legible, square 1:1, product fills 75% of frame, even crop margin. No hands, props, text, clutter or glare.
EXAMPLE: Sage-green matte ceramic mug, handle right, centred on matte white backdrop, large softbox upper-left, soft fill and contact shadow, eye-level three-quarter, 85mm at f/8, minimal premium catalogue style, true colour, square 1:1, mug fills 75% of frame, no hands, props or text.
"""

assert 1 <= len(ENTRY) <= 780, len(ENTRY)
assert len(ENTRY.split()) < 120, len(ENTRY.split())
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(len(ENTRY), "chars,", len(ENTRY.split()), "words")
