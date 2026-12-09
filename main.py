"""ETH tomorrow: sharpest price call (gate: 1-240 chars, 1-2 sentences).

Verified context, 2026-12-09 ~01:30 UTC: ETH ~$1,433, 24h range
$1,407-$1,464, down ~14% in a week and ~32% in a month. The price is
sitting just above its 24-hour low after a steep slide, so the call
has to commit, name one checkable catalyst, and pin an exact level
that proves it wrong.

Candidates considered:

1. "ETH probably goes down tomorrow because sentiment is weak after a
   big selloff, and I'm wrong if it goes back above $1,500."
   Direction is there, but "sentiment is weak" is a theme, not a
   catalyst anyone can check afterwards, "probably" hedges, and
   $1,500 is a round number floating far above the $1,464 high --
   it proves nothing until long after the call is dead.

2. "ETH bounces tomorrow as oversold buyers step in, invalidated
   below $1,400." Commits, but "oversold buyers" is unfalsifiable
   and $1,400 is a round number just under the real $1,407 low;
   a trader judge will smell the approximation.

3. "ETH goes lower tomorrow if $1,407 breaks, wrong above $1,464."
   Uses the real range, but it is conditional rather than a call,
   names no catalyst, and gives no destination, so it reads as a
   level alert, not a forecast.

V1 was candidate 1. Why it was revised: "probably" and "sentiment
is weak" fail the brief's first tests -- no checkable catalyst and
a hedged direction -- and $1,500 is an invalidation so far above
the $1,464 high that the call could be dead for hours before it
is "proven" wrong.

Final line: it commits to down with no hedge, names one catalyst
anyone can verify afterwards (the break of the exact $1,407
24-hour low triggering stop-loss selling from longs trapped by
the 14% weekly slide), gives a destination ($1,320, the air
below the low), and pins invalidation to one exact price -- a
close above $1,464, the 24-hour high, which would mean buyers
reclaimed the whole range and the breakdown thesis is simply
wrong. Direction, catalyst, and invalidation all point the same
way, in two sentences.
"""

import os

LINE = (
    "ETH falls tomorrow: a break of $1,407, the 24-hour low, "
    "triggers stop-loss selling from trapped longs toward $1,320. "
    "I am wrong on any close above $1,464."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
