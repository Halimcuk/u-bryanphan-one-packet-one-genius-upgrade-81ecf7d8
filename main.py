"""One Packet, One Genius Upgrade entry writer.

Writes a single vivid sentence naming the one upgrade that lifts a
packet of instant noodles toward a restaurant-grade bowl: blooming the
seasoning oil with garlic and chilli before the noodles go in.

Standard library only, no network access, fully deterministic output.
"""

import os
import shutil

ENTRY = (
    "Fry the seasoning oil with garlic and dried chilli until it crackles "
    "and smells smoky, then toss the noodles in so each strand comes out "
    "glossy, slick and humming with heat."
)

MIN_CHARS = 1
MAX_CHARS = 180


def resolve_output_dir():
    """Resolve the output directory in make.fun order.

    1. MAKEFUN_OUTPUT_DIR when set.
    2. The shared /output directory when it exists and is writable.
    3. A local output/ directory next to this file.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    shared = "/output"
    if os.path.isdir(shared) and os.access(shared, os.W_OK):
        return shared
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main():
    line = ENTRY
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be only whitespace"
    assert line == line.strip(), "entry must not start or end with whitespace"
    assert MIN_CHARS <= len(line) <= MAX_CHARS, (
        "entry is %d characters, outside the allowed %d-%d range"
        % (len(line), MIN_CHARS, MAX_CHARS)
    )

    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
# Clear the output directory one entry at a time; never remove the
# directory itself (on the grading machine it is a mounted volume).
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
