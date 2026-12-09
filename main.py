"""SOL lowest-price call for the next 24 hours.

The script keeps one forecast line, checks it against the 180-character
gate, and drops it into entry.txt under the output directory.
"""

import os

FORECAST = (
    "SOL's lowest price in the next 24 hours is $57.60, because the lows "
    "have risen every day since the December 5 bottom at $53.02 and the "
    "next dip stops at a higher low."
)
# $57.60 sits just above the published $57.23 downside target: close enough to be a real test, far enough to respect the rising-lows pattern.

LIMIT_CHARS = 180


def build_entry():
    forecast = FORECAST.strip()
    if not forecast:
        raise ValueError("forecast line is empty")
    if len(forecast) > LIMIT_CHARS:
        raise ValueError(
            f"forecast is {len(forecast)} characters, over the "
            f"{LIMIT_CHARS} limit"
        )
    return forecast


def emit():
    forecast = build_entry()
    dest_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(dest_dir, exist_ok=True)
    target = os.path.join(dest_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(forecast + "\n")
    print(f"Wrote {len(forecast)} characters to {target}")


if __name__ == "__main__":
    emit()
