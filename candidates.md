# What Your Phone Battery Really Thinks of You — working notes

## Round 1 — candidate pool

Verdict lens: deadpan witness, one specific weekday detail, joke never
explained, single complaint (no stacking).

| # | Line | W | Ch | Notes |
|---|------|---|----|-------|
| 1 | Three percent left because you spent two hours comparing air fryers instead of sleeping, which frankly explains your entire twenties. | 20 | 133 | Good detail, but "which frankly explains" explains the joke; runs long. |
| 2 | You drained me to 3% zooming in on an ex's brunch photos, confirming that moving on is not on your calendar. | 21 | 108 | Funny but "confirming that..." is a tacked-on explanation. |
| 3 | I am fading out at three percent while you order delivery beside rotting spinach, so clearly forethought is not your strong suit. | 22 | 129 | Two details (delivery + spinach), ending editorializes. |
| 4 | I am at three percent and the charger is two feet away, which explains your entire five-year plan. | 18 | 98 | Best of the starters; "which explains" still spells it out. |
| 5 | You gave my final minutes to comparing four identical beige sweaters you cannot afford; nobody is surprised you are broke. | 20 | 122 | Funny, but "nobody is surprised" is a second punchline stacked on the first. |
| 6 | You still have forty-seven browser tabs open from April, so I am shutting down rather than pretending you ever finish anything. | 21 | 127 | Long; the "pretending" clause drags the landing. |
| 7 | You spent my last 3% googling "why am I always tired" at 1 a.m. | 14 | 63 | Razor-sharp relatability — the search query indicts itself; a.m. clinches it. |
| 8 | My last 3% went to your fourth rewatch of a TED talk about discipline. | 14 | 70 | Good irony (discipline talk, fourth rewatch), slightly less universal. |
| 9 | Three percent left, charger two feet away — a perfect scale model of your five-year plan. | 16 | 89 | Punchy, but "perfect scale model" is a set-up phrase. |
| 10 | 3% left, charger two feet away — a working scale model of your five-year plan. | 15 | 78 | Tighter version of 9; "working scale model" is the sharper phrase. |

New candidates 7–10 all beat or match the starters on economy.

## Round 2 — top 4 ranking

Scored on funniness (F), relatability (R), economy (E), and lands-cold
speed (S): 1 = best.

| Line | F | R | E | S | Verdict |
|------|---|---|---|---|---------|
| 7 (google "why am I always tired" at 1 a.m.) | 1 | 1 | 1 | 1 | The detail IS the punchline; zero explanation, 14 words. Winner. |
| 10 (charger two feet away, scale model) | 3 | 2 | 2 | 2 | Great structure, but slightly more constructed/less observed. |
| 8 (fourth rewatch of discipline TED talk) | 2 | 4 | 3 | 3 | Funny irony, niche audience, weakest everyday reach. |
| 5 (beige sweaters) | 4 | 3 | 4 | 4 | Strong but stacked second punchline; longest of the four. |

## Round 3 — polish

Winner: line 7. Tightening pass:
- "You spent my last 3% googling..." — the battery witnessing + the exact
  search query is the whole joke; nothing to cut without losing the detail.
- Considered "Googled" capital / dropping "You spent my last 3% on" —
  weaker witness voice, rejected.
- Considered "at 1 a.m." → "at midnight" — one char longer, rejected.
- Kept double quotes around the query; a.m. lands the final beat.

Final line (14 words, 63 characters):
You spent my last 3% googling "why am I always tired" at 1 a.m.

## Round 4–5 — review and final verification

Round 4 review: re-ran main.py; it wrote and printed the final line to
/output/entry.txt with no errors. Winner still beats the runner-up
("3% left, charger two feet away — a working scale model of your
five-year plan") on cold read: the search query indicts itself, while
the runner-up needs a half-beat to decode its metaphor. No edits made.

Round 5 constraint check (all pass):
- One line: no newline in the string — pass.
- Words: 14 of 25 allowed — pass.
- Characters: 63 of 200 allowed — pass.
- Battery at 3 percent voice: "my last 3%" — deadpan first-person
  witness, pass.
- Verdict on life choices: the 1 a.m. self-help search is the verdict,
  unexplained, single complaint — pass.
- main.py constraints: stdlib only, writes /output/entry.txt with
  local output/ fallback, prints the line, in-code asserts — pass.
