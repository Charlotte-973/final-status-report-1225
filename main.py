#!/usr/bin/env python3
"""Write one dramatic, funny final line from a phone at 1% battery.

Deterministic and standard-library only: the same line is written on
every run to /output/entry.txt (falling back to ./output/entry.txt when
/output cannot be created or written, e.g. on a local machine).
"""

from pathlib import Path

# Revised from a longer "cause of death" prose draft: four short
# status-report beats in the phone's own UI voice -- premise first,
# screen dimming, the patience joke, then the charger secret as the
# final punch. Shorter, sharper, and unmistakably the dying phone.
LINE = (
    "Battery: 1%. Screen: dimming. Patience: 0%. "
    "Charger location: dying with me."
)


def write_line() -> Path:
    candidates = [Path("/output/entry.txt"), Path("output/entry.txt")]
    last_error: OSError | None = None
    for target in candidates:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE, encoding="utf-8")
            return target
        except OSError as exc:  # e.g. /output not writable locally
            last_error = exc
    raise RuntimeError(f"could not write entry.txt: {last_error}")


if __name__ == "__main__":
    write_line()
