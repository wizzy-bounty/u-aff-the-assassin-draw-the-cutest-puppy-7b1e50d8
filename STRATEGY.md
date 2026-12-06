# Strategy note — Draw the Cutest Puppy

## Objective

The entry aims to win the pairwise judge comparison by making the puppy read
as unmistakably cute in the first glance. The official judging order puts a
code-drawn puppy first, then immediate charm, craft, originality, and theme
fit. The composition therefore gives the puppy's face nearly the whole canvas
instead of spending space on scenery or secondary storytelling.

## Chosen composition

`main.py` draws a golden puppy in a large, front-facing close-up. The main
cuteness cues are deliberately oversized and easy to read at thumbnail size:
round highlighted eyes, long floppy ears, a cream muzzle, blush, a small
tongue tip, and one raised paw beside the cheek with visible pink toe-beans.
A heart-shaped forehead patch and heart collar tag give the portrait a
recognizable identity without obscuring the face. A small teal butterfly by
one ear adds a light focal accent and a touch of originality.

## Craft and implementation

The image is built procedurally from ellipses, circles, polygons, rings, and
alpha-blended color layers. Rendering at twice the final resolution and then
downsampling softens the shape edges while keeping the drawing deterministic.
Warm cream, peach, golden-brown, and pink tones keep the portrait soft; the
darker eyes, nose, collar, and butterfly provide enough contrast for the face
to remain clear. Sparse hearts, sparkles, bokeh dots, and a blanket band fill
the background without competing with the puppy.

## Compliance

The program uses only the Python standard library, reads no external artwork
or data, makes no network calls, and writes one 1024×1024 PNG named
`entry.png` to the configured output directory. This keeps the entry inside
the competition's image gate and ensures that every run produces the same
original, code-drawn puppy.
