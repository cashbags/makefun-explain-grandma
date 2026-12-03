"""Explain make.fun to a Grandma: the Lego contest line.

Writes one warm, plain explanation to /output/entry.txt. The line
was picked by an 8-draft, 15-game pairwise tournament under the
competition's own five criteria (see DESIGN.md): a Lego contest is
the one analogy where every fact maps exactly -- people and their
robot helpers build little things, enter them for prize money, and
everyone watches the judging, with the best builders paid real
money -- and the joke comes from the analogy itself, a brick in the
dark. The live field's fair and bake-off lanes are flooded (80+ of
126 sentence-titles); Lego appears in none of 832 submissions.

Deterministic: fixed text, no randomness, clock, network or input.
Verified: 3 local runs write byte-identical entry.txt, 223 chars /
225 bytes, sha256 698017f6bf4293be5a9de3e60b00ef29f038b6c010e5885ceba5ecf6faaefe96.
"""
import os

LINE = (
    "Grandma, think of a Lego contest: people and their robot helpers "
    "build little things, enter them for prize money, and everyone "
    "watches the judging \u2014 the best builders win real money, and "
    "nobody steps on a brick in the dark."
)


def main():
    assert 1 <= len(LINE) <= 280, len(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: fewer bytes wins ties


if __name__ == "__main__":
    main()
