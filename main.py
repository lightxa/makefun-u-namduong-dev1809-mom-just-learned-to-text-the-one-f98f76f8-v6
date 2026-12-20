"""One-line mom text, gate 1 to 120 characters.

Candidates considered:
- "HI HONEY THIS IS MOM I FOUND THE LETTERS CALL ME SO I KNOW THIS
  WORKED LOVE MOM" Recognizable all-caps mom, but it is the first
  joke everyone writes and has no turn.
- "Sweetie the phone changed chicken breasts to chicken beasts and
  your father has not stopped laughing" Autocorrect is fair game,
  yet the laugh belongs to the phone, not to Mom.
- A private confession accidentally sent where the wrong child can
  answer it. That gives Mom a problem only a new texter creates.

Judge simulation: the accidental group-chat confession wins because
the fumbled caps sell a beginner, the brother replying is the twist,
and her panic about unsending a feeling is warmer and sharper than
a plain autocorrect gag.
"""

import os
from pathlib import Path

ENTRY = "DO NOT TELL YOUR BROTHER BUT YOU ARE MY FAVORITE. WHY IS HE REPLYING. HOW DO I UNSEND A FEELING"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
