"""A router confesses why it dies at the worst moment nightly.

Confessions considered under the blinking lights:
  + I reboot when the microwave and I make eye contact.
  + Your neighbours' networks bully me on every channel I pick.
  + I die at 11:47 p.m. because the whole building starts
    streaming, microwaving, then blaming the one blinking box.
  + The firmware update chose tonight, as firmware updates do.
  + I can carry your video call or your dignity, not both.
  + Someone keeps unplugging me to charge a phone at 98 percent.

The 11:47 line wins: a precise nightly timestamp, three simultaneous
culprits, and deadpan self-pity from the blinking box itself. One
sentence, no melodrama, just a small machine telling the truth.
"""

import os
from pathlib import Path

CONFESSION = (
    "I die at 11:47 p.m. because the whole building starts "
    "streaming, microwaving, then blaming the one blinking box."
)

if __name__ == "__main__":
    assert "\n" not in CONFESSION
    assert CONFESSION.endswith("box."), "one sentence, ending once"
    assert len(CONFESSION) <= 200, len(CONFESSION)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(CONFESSION + "\n", encoding="utf-8")
    print(f"{len(CONFESSION)} chars of router honesty")
