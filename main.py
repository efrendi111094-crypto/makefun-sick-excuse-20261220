"""Funniest Excuse for Calling in Sick: one line, at most 160 chars.

One concrete accident at a specific time: a toddler, a glue stick at
6:40, eyelids glued shut, and an urgent-care nurse too busy laughing
to help. The excuse sounds impossible to fake and worse to explain.
"""

from pathlib import Path

LINE = (
    "Sorry, I can't come in: my toddler glued my eyelids shut with "
    "a glue stick at 6:40 and the urgent-care nurse is still "
    "laughing too hard to help."
)
MAX_CHARS = 160


def entry_text() -> str:
    """Return the single line, checked against the gate's cap."""
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE, "entry must be one line"
    assert len(LINE) <= MAX_CHARS, f"{len(LINE)} chars exceeds {MAX_CHARS}"
    return LINE


def write_entry(text: str) -> Path:
    """Write to /output (grader) with a local fallback; verify readback."""
    payload = text + "\n"  # exactly one trailing newline
    last_error: OSError | None = None
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(payload, encoding="utf-8")
        except OSError as exc:  # /output may be read-only locally
            last_error = exc
            continue
        written = target.read_text(encoding="utf-8")
        assert written == payload, "readback does not match entry"
        assert len(written.rstrip("\n")) <= MAX_CHARS
        return target
    raise RuntimeError(f"could not write entry.txt: {last_error}")


def main() -> None:
    text = entry_text()
    write_entry(text)
    print(text)
    print(f"({len(text)} characters, {len(text.split())} words)")


def audit_excuse(text: str) -> dict:
    """Second-pass audit added after the first local run.

    The excuse lands on three concrete beats: the glue stick, the
    6:40 timestamp, and the nurse who cannot stop laughing. This
    check pins those beats so a later edit cannot quietly flatten
    the scene into a generic sick note.
    """
    beats = ("glue stick", "6:40", "nurse", "eyelids")
    missing = [beat for beat in beats if beat not in text]
    assert not missing, f"excuse lost its concrete beats: {missing}"
    assert text.endswith("."), "excuse should close like a real text"
    return {"beats": len(beats), "chars": len(text)}


if __name__ == "__main__":
    audit_excuse(entry_text())
    main()
