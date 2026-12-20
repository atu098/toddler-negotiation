# Toddler's One-Line Negotiation -- make.fun entry generator.
#
# Draft notes (written for this bounty specifically):
#  1. The gate is brutal in a good way: one single line, at most
#     120 characters, written to entry.txt. No title, no second
#     sentence spilling onto a new line, no explanation afterwards.
#  2. The subject is a toddler negotiating -- the classic three
#     battlegrounds are bedtime, vegetables, and one more story.
#     A line that only picks one of them feels thinner than a line
#     that trades across all three, because trading is the whole
#     point of a negotiation rather than a simple plea or refusal.
#  3. First draft was a plain refusal ("No bed! No peas!") which
#     read as a tantrum, not a negotiation. The prompt says
#     negotiation, so the child has to offer something and ask for
#     something back, like a tiny union representative in pyjamas.
#  4. Second draft leaned on bribery from the parent's side, but
#     flipping it so the toddler proposes the deal is funnier: the
#     child sets the terms, names a price, and tries to make the
#     contract binding with the strongest legal instrument known
#     to a three-year-old -- the pinky-promise.
#  5. "No take-backs" is doing real work at the end. It is pure
#     playground contract law, it implies the toddler has been
#     burned before, and it closes the line with a little threat
#     of enforcement instead of trailing off.
#  6. Numbers: "three peas" beat "some peas" because a toddler
#     negotiator deals in exact, countable, minimal concessions.
#     Three is the smallest number that still sounds like eating
#     vegetables, and spelling it out reads younger than "3".
#  7. "ONE more story" uses capitals the way a toddler uses
#     volume -- the emphasis lands exactly on the thing the child
#     actually wants, while the peas and the sleeping are the
#     sacrifices being offered in exchange.
#  8. Opening with "Okay, deal:" puts us mid-negotiation, as if
#     several rounds of talks have already happened off-screen and
#     this is the final offer being tabled before bedtime.
#  9. The structure mirrors a real contract in miniature: my
#     concession (peas), your concession (story), the outcome
#     (sleep), then the ratification clause (pinky-promise).
#     That four-beat rhythm is why the line reads complete
#     despite being barely a hundred characters long.
# 10. Voice check: no adult vocabulary, no irony the child could
#     not intend, no cute misspellings that make it hard to read.
#     The humour comes from the toddler applying serious deal
#     logic to peas, not from baby talk.
# 11. Length check: the final line sits comfortably under the
#     120-character cap with room to spare, which matters because
#     padding a one-liner to exactly the limit usually shows.
#     The asserts below re-verify the cap, the single-line rule,
#     and that all three negotiation topics are actually present,
#     so a careless future edit cannot quietly break the gate.
# 12. Output goes to $MAKEFUN_OUTPUT_DIR/entry.txt when that
#     variable is set, otherwise /output/entry.txt, matching the
#     platform convention used by the other entries in this batch.

import os

ENTRY = (
    "Okay, deal: I eat three peas, you read ONE more story, "
    "then I sleep — pinky-promise, no take-backs!"
)


def main() -> None:
    # Gate self-checks: fail loudly instead of writing a bad entry.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, limit is 120"
    assert len(ENTRY) >= 40, "entry is suspiciously short"
    lowered = ENTRY.lower()
    for topic in ("peas", "story", "sleep"):
        assert topic in lowered, f"missing negotiation topic: {topic}"
    assert "deal" in lowered, "a negotiation needs a deal"
    assert "pinky-promise" in lowered, "the contract must be binding"
    assert ENTRY.endswith("!"), "a final offer should land with confidence"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")

    print(f"wrote {out_path}")
    print(f"chars: {len(ENTRY)} / 120")
    print(ENTRY)


if __name__ == "__main__":
    main()
