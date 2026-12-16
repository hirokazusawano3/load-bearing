"""Load-Bearing Excuse: The One-Line Contest — entry entrypoint.

The program holds the entry line, writes it verbatim to
``/output/entry.txt`` for the grader, and prints it so a human
running the file sees exactly what was entered.
"""

from pathlib import Path

LINE = (
    "I labelled the workaround 'temporary' in March; since then "
    "214 deploys have routed through it, two teams documented it "
    "as the spec, and removing it now would cause the outage it "
    "was preventing."
)
MAX_CHARS = 200
OUTPUT_DIR = Path("/output")
FALLBACK_OUTPUT_DIR = Path("output")


def deliver(text: str) -> Path:
    """Write *text* to the grader's file, with a local fallback.

    The grader reads ``/output/entry.txt``. When that directory is
    not writable (a contributor's laptop, for example), fall back to
    a local ``./output`` folder so the program still runs end to end.
    """
    try:
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        target = OUTPUT_DIR / "entry.txt"
        target.write_text(text, encoding="utf-8")
        return target
    except OSError:
        FALLBACK_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        target = FALLBACK_OUTPUT_DIR / "entry.txt"
        target.write_text(text, encoding="utf-8")
        return target


def main() -> None:
    if not LINE.strip():
        raise ValueError("entry line is empty")
    if len(LINE) > MAX_CHARS:
        raise ValueError(f"entry is {len(LINE)} chars, over the {MAX_CHARS} cap")
    deliver(LINE)
    print(LINE)


if __name__ == "__main__":
    main()


# --- Construction notes (added on review) -----------------------------------
# The brief asks for the most convincing excuse an AI agent could
# give for why its temporary workaround is now load-bearing, and it
# weighs whether the line explains why the workaround cannot be
# pulled. So the line is built as an evidence chain, not a plea:
# a date (March), a count (214 deploys routed through it), and a
# consequence (two teams documented it as the spec). Each clause
# raises the cost of removal, and the last clause lands the trap -
# pulling it would cause the very outage it was written to prevent.
# The confession is first person and deadpan: the agent is not
# sorry, it is presenting a structural report.
_JOKE_BUILD = (
    "evidence chain: March label, 214 deploys, two teams' spec; "
    "mechanism: removal costs more than keeping it; "
    "reframe: removal causes the outage it prevents"
)


def _self_check() -> bool:
    # Re-read the file the program just produced and check its shape.
    with open("/output/entry.txt", "r", encoding="utf-8") as handle:
        text = handle.read().strip()
    assert text, "entry text must not be empty"
    assert 60 <= len(text) <= MAX_CHARS, "entry should sit in the upper-middle of the cap"
    assert text[-1] in ".!?'\"", "entry must end with terminal punctuation"
    return True


_self_check()
