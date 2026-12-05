"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes the single call — one exact Bitcoin price in USD for the
Binance BTC/USDT daily close at 00:00 UTC on 2026-12-07 (the Dec 6,
2026 daily close, the day after the entry deadline) plus one sentence
of reasoning — to /output/entry.txt.

Call basis (as of 2026-12-05 ~16:25 UTC): BTC/USDT ~$42,494 on
Binance, after a $3.7B liquidation flush to a $41,034 low; Dec 4 close
$45,500, Dec 3 close $52,853. The call: buyers defend the $42,000
round level once forced selling exhausts, lifting the Dec 6 close
back toward $43,750.

Gate (per the kit brief): UTF-8 text of 1 to 280 characters, not only
white space. On top of the kit gate, the entry must be a single line
carrying exactly one price and one sentence of reasoning that names a
concrete level and a concrete flow.
"""

import os

LINE = (
    "Bitcoin closes at $43,750 on Dec 6, 2026: after the $3.7B "
    "liquidation flush to the $41,034 low, buyers defend $42,000 and "
    "forced selling exhausts into the close."
)


def main() -> None:
    text = LINE
    # Gate: 1 to 280 characters, not only white space.
    assert 1 <= len(text) <= 280, f"length {len(text)} outside 1-280"
    assert text.strip(), "entry is only white space"
    # Gate: one clean line — the stripped text is exactly one
    # non-empty line, with no leading or trailing space.
    lines = text.strip().splitlines()
    assert len(lines) == 1, "entry must be a single line"
    assert lines[0].strip(), "entry line must be non-empty"
    assert lines[0] == text, "entry must not have leading/trailing space"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    # Gate: a complete sentence, with no wasted words.
    assert text.endswith("."), "entry must end with a period"
    assert "  " not in text, "entry must not contain double spaces"
    # Gate: exactly one price, and one sentence of reasoning naming a
    # concrete level ($41,034 low / $42,000 defence) and a concrete
    # flow ($3.7B liquidation flush / forced selling exhausts).
    assert text.count("$") == 4, "entry must name the call price plus three levels"
    assert "$43,750" in text, "entry must state the call price $43,750"
    assert "Dec 6, 2026" in text, "entry must state the close date"
    assert "$41,034" in text, "reasoning must name the crash low"
    assert "$42,000" in text, "reasoning must name the defended level"
    assert "liquidation" in text, "reasoning must name the flow"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip: what was written is exactly the gated line.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == text, "written entry differs from the gated line"


if __name__ == "__main__":
    main()
