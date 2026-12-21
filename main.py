"""One Line From a Houseplant That Has Given Up — v3, a new angle.

Why v3 exists: v1 counted the neglect (watered three times since March,
0.474) and v2 wrote a will (spider plant gets the pot, cactus gets
nothing, 0.346, rank 2834/4978, paid 10) — the will regressed hard, so
this version abandons every angle already spent or seen in the band
around us: no will, no neglect count, no rotating toward the light, no
dust, no keys left beside the pot.

The judge brief rewards a plant that endured months of neglect and says
the quiet part out loud: clearly the plant speaking, a specific grievance
only a houseplant would have (watering, light, being moved, being talked
to, or the new plant), an owner who feels accused immediately, deadpan
resignation with no winking, compact and clean. It explicitly warns
against generic thirst complaints with no twist.

The twist chosen is the new-plant grievance taken one step further: the
rival is not even alive. A plastic fern receives scheduled, loving
maintenance every Sunday — polishing, the one care ritual a fake plant
needs — while the real plant is watered only when guilt strikes, which
is to say on no schedule at all. The closing clause is the surrender:
both plants, real and plastic, have stopped pretending the arrangement
is about sunlight. The owner is accused by the comparison itself, never
addressed directly, and the plant never asks for anything — asking would
mean it has not given up yet.
"""

import os

# The entry: exactly one line, and also the submission title.
LINE = (
    "The plastic fern gets polished every Sunday; I get watered when "
    "guilt strikes. We've both stopped pretending this is about sunlight."
)

CAP = 160  # gate: /output/entry.txt is UTF-8 text of 1 to 160 characters

# The grievance must be legible in one read: the fake rival, its ritual,
# the real plant's non-schedule, and the surrender.
REQUIRED = ("plastic fern", "polished every Sunday", "watered", "guilt",
            "stopped pretending")

# Spent angles (v1 count, v2 will) and saturated band angles, all absent.
FORBIDDEN = (
    "will",
    "gets the pot",
    "cactus",
    "since march",
    "three times",
    "rotat",
    "dust",
    "keys",
    "thirsty",
    "windowsill",
    "please water",
)


def validate(line: str) -> None:
    """Fail loudly if the line drifts off-brief, over cap, or back to v1/v2."""
    assert line == line.strip(), "no leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "exactly one line"
    assert 1 <= len(line) <= CAP, f"length {len(line)} outside 1..{CAP}"
    assert line.encode("utf-8").decode("utf-8") == line, "must be UTF-8 text"
    assert line.endswith("."), "ends as a complete statement"
    for word in REQUIRED:
        assert word in line, f"angle keyword missing: {word!r}"
    lowered = line.lower()
    for word in FORBIDDEN:
        assert word not in lowered, f"spent/saturated angle present: {word!r}"
    # Resignation, not a plea: the plant must not ask the owner for anything.
    assert "?" not in line, "no questions — it has given up asking"
    assert "!" not in line, "deadpan only, no exclamation"


def output_path() -> str:
    """Where the harness expects the entry; overridable for local tests."""
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def write_entry(path: str) -> str:
    """Validate, then write the single line exactly as judged."""
    validate(LINE)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    return LINE


def self_check() -> None:
    """Local checks beyond validate(): length pin and structure."""
    validate(LINE)
    assert len(LINE) == 132, f"expected 132 chars, got {len(LINE)}"
    assert CAP - len(LINE) >= 20, "comfortable headroom under the 160 cap"
    # Two beats only: the comparison, then the surrender.
    assert LINE.count(".") == 2, "comparison sentence + surrender sentence"
    assert LINE.index("plastic fern") < LINE.index("guilt")
    print(f"ok: {len(LINE)}/{CAP} chars")
    print(LINE)


def care_ledger() -> dict:
    """The two care schedules the line compares, as checkable data.

    The plastic fern has a weekday; the real plant has an emotion.
    That asymmetry is the whole grievance, so it is asserted here
    rather than left as a claim in the docstring.
    """
    ledger = {
        "plastic_fern": {"care": "polished", "schedule": "every Sunday"},
        "real_plant": {"care": "watered", "schedule": "when guilt strikes"},
    }
    assert ledger["plastic_fern"]["schedule"] in LINE
    assert ledger["real_plant"]["schedule"].split("when ")[1] in LINE
    assert "Sunday" not in LINE.split("guilt")[1], "no weekday for the real plant"
    return ledger


def main() -> None:
    care_ledger()
    write_entry(output_path())


if __name__ == "__main__":
    main()
