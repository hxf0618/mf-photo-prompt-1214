import os

# Revision: locked the lens slot to 85mm at f/8 so sellers stop
# getting warped product shapes from wide-angle defaults.
ENTRY = (
    "FORMULA: Studio photo of [product + material/color], centered on "
    "[background: seamless matte pastel / marble / linen], "
    "[angle: 45-degree hero / top-down flat lay], "
    "[lens: 85mm, f/8, sharp front-to-back], "
    "[lighting: softbox key left at 45 degrees, white fill right, soft shadow], "
    "[props: 1-2 scale cues], "
    "[style: clean e-commerce, true color, no text/people, square crop]. "
    "Reuse: change only the brackets.\n"
    "EXAMPLE: Studio photo of a matte sage ceramic mug, centered on seamless "
    "warm-cream background, 45-degree hero angle, 85mm f/8, softbox key left, "
    "white fill right, coffee beans as scale cue, clean e-commerce, true color, "
    "no text, square crop."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
