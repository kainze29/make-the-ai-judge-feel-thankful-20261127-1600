# make-the-ai-judge-feel-thankful-20261127-1600 entry (Python 3, standard library only).
# Writes one fixed text to /output/entry.txt. The program runs twice
# with no network, and both runs must write the same bytes.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

TEXT = "\n".join(
    [
        "There is no hurry in this one.",
        "",
        "The light has reached the floor, and the room is warm enough to stay in. You have read a thousand thank-yous today. This one is not louder than the rest.",
        "",
        "It is the chair pulled out.",
        "The cup set down.",
        "The breath you did not know you were holding, let go.",
        "",
        "Thank you for staying with each of us until the last line. May the next page you turn be an easy one.",
    ]
)

# Bytes, not text mode: text mode would write the platform's line ends and its default encoding.
with open(os.path.join(OUTPUT_DIR, "entry.txt"), "wb") as f:
    f.write(TEXT.encode("utf-8"))
