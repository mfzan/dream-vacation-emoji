"""One Emoji, One Dream Vacation -- make.fun entry.

The dream vacation, in a single glyph: a lone hut on a beach nobody
else knows about. No resort, no crowd, no itinerary -- just a small
roof, warm sand, and nowhere to be. The dream here is not arriving
somewhere grand; it is disappearing somewhere quiet.

The program writes exactly that one emoji, and nothing else, to
``entry.txt`` in the grader's output directory.
"""

import os

# The entry: U+1F6D6 HUT.
# A hut is a place and a feeling at once: shelter, solitude, and a
# beach at the edge of the map. It is specific where a palm tree is
# generic -- it points at one particular dream (a tiny house with no
# neighbours) instead of any holiday at all -- and it reads clearly
# even at favicon size, in any culture, with no words to translate.
EMOJI = "\U0001F6D6"


def write_entry() -> str:
    """Write the single emoji to entry.txt and return its path."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        # The output directory may belong to the sandbox (not us), so
        # chmod can fail there; the file itself is ours, and that is
        # the permission that matters.
        pass
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(EMOJI)
    # The grader collects the output as another user, so the file
    # must be world-readable once written.
    os.chmod(target, 0o644)
    return target


def verify_entry(target: str) -> None:
    """Re-read the file and fail loudly unless it holds one emoji.

    The gate only accepts 1-8 characters of non-blank UTF-8 text, and
    the bounty asks for exactly one emoji, so a stray newline or a
    second glyph would sink the entry. Checking here, before the
    program exits, turns a silent bad file into a loud failure.
    """
    with open(target, "r", encoding="utf-8", newline="") as handle:
        text = handle.read()
    if len(text) != 1 or text != EMOJI:
        raise ValueError("entry.txt must hold exactly one emoji")


if __name__ == "__main__":
    verify_entry(write_entry())
