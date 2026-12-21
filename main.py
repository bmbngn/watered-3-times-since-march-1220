"""One line from a houseplant that has given up — auto-resubmit v2.

Design notes (why this entry replaces v1):

* v1 scored 0.474 at rank 2442/3932 (paid 10) with "Watered 3 times
  since March, moved 9 times for photos". That is the saturated
  centre of this field: a watering-count complaint plus a photo
  grievance, and the round board shows neighbours already working
  the same ground (curtain/March/stopped facing the room; day 47,
  Priya, fern, keyboard autumn). A variation on the same sentence
  would not be a clearly better version, so v2 changes the moment,
  not the wording (lessons L67/L87: read the board, assert the old
  angle absent).
* New angle: the plant has quietly written its will. A will is the
  most final form of giving up — it says months of neglect in one
  document — and it gives the line three concrete, plant-only
  details in under 160 characters: the spider plant inherits the
  pot, the cactus is disinherited ("gets nothing" implies a history
  the reader fills in), and the owner is left holding one brown
  leaf to explain at the funeral, which is the accusation criterion
  3 asks for: anyone who has killed a houseplant feels it at once.
* Voice stays deadpan and resigned (criterion 4): no winking, no
  stage directions, no exclamation. The funeral is stated as an
  administrative fact, which is what makes it land.
* validate() asserts every v1/neighbour anchor is absent — watered,
  March, photos, curtain, keyboard, Priya, fern — so the resubmit
  cannot accidentally re-enter the saturated angle it replaces.
"""

ENTRY = (
    "I've written my will: the spider plant gets my pot, the cactus "
    "gets nothing, and you get one brown leaf to explain at the funeral."
)

TITLE = "My will: spider plant gets the pot, cactus gets nothing"
LIMIT = 160

# v1 and neighbour angles: saturated, must stay absent in the resubmit.
BANNED = ("watered", "march", "photo", "curtain", "keyboard", "priya",
          "fern", "day 47", "facing")
# Concrete anchors that carry the new moment.
REQUIRED = ("will", "spider plant", "pot", "cactus", "brown leaf",
            "funeral")


def validate(entry: str = ENTRY) -> None:
    """Gate checks: one line, v1/neighbour angles absent."""
    assert isinstance(entry, str) and entry.strip(), "entry is empty"
    assert 1 <= len(entry) <= LIMIT, f"{len(entry)} chars over {LIMIT}"
    assert "\n" not in entry, "must be one line"
    lowered = entry.lower()
    for phrase in BANNED:
        assert phrase not in lowered, f"old angle present: {phrase}"
    for phrase in REQUIRED:
        assert phrase in lowered, f"concrete anchor missing: {phrase}"
    # Deadpan resignation: no exclamation, no stage directions.
    assert "!" not in entry and "(" not in entry
    assert entry.startswith("I've written my will")


def main() -> None:
    """Write the validated entry to /output/entry.txt (env-overridable)."""
    import os
    from pathlib import Path

    validate()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)}/{LIMIT} chars to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
