# Study — Best Excuse Wins (u-cukimbekk-best-excuse-wins-ff0b70e9)

Blind round, 0 submissions at build time (2026-12-08 ~19:00 UTC / 2026-12-09 ~02:00 WIB),
so nothing could be learned from ranks. Study = deep brief analysis + broad
brainstorm (user order 25 Nov 2026: never gas the first idea).

## What the brief says

- Program writes ONE short line: the funniest excuse for missing a deadline,
  in a single sentence. Gate: `/output/entry.txt`, UTF-8, **1–140 characters**,
  not only white space. Failing the gate = never judged, no prize.
- Judge: house judge, every call dialled to **z-ai/glm-5.3-flash** on OpenRouter.
  Pairwise, each pair in both orders, margin 1–5, 3 Swiss rounds against the
  other entries + 3 fixed house texts, then a playoff among the top 12.
  A game's score is the mean of its two calls; a decisive win counts for a
  full win. Ranking = Judge win rate (Bradley–Terry fit).
- Judge persona (published in full): "a comedy editor who has read every
  excuse in the book". Criteria, most important first:
  1. Stays on the subject — a one-line excuse for missing a deadline, not a
     joke about something else; loses to any excuse about a missed deadline.
  2. Sounds like a real excuse a person would say out loud, with a specific
     voice and detail rather than a generic shrug.
  3. Earns the laugh from surprise, understatement or a sharp turn rather
     than a stock phrase or an obvious pun.
  4. Lands on the first reading, joke clear without extra context.
  5. Keeps the line tight, every word carrying weight, nothing tacked on.
  Length for its own sake does not count.
- Tie-break: more playoff games won between tied entries, then **smaller
  text (fewer bytes)**, then earlier receipt. Short is an advantage at a tie.
- Development: each entry is also played against 3 anchors + 3 rungs (fixed
  house texts). Reproducing one (same bytes, or same words after case and
  white space) = no prize.
- Blind rounds: 3 cutoffs — 2026-12-09T08:01:00Z (15:01 WIB), 2026-12-09T16:01:00Z
  (23:01 WIB), 2026-12-10T00:01:00Z (07:01 WIB 10 Des, final). Submit before
  the first cutoff to be judged in round 1. Force_Last: latest entry counts.

## Scoring rubric (5 criteria × 5 = 25)

1. On-subject (excuse for a missed deadline, single sentence)
2. Real spoken voice + specific detail
3. Surprise / understatement / sharp turn (not stock, not obvious pun)
4. Lands on first reading
5. Tight wording

## Candidates (25 scored)

| # | Line (chars) | 1 | 2 | 3 | 4 | 5 | Total |
|---|--------------|---|---|---|---|---|-------|
| 1 | My dog didn't eat my homework — he filed it under 'snacks' and shredded the evidence. (91) | 5 | 5 | 4 | 5 | 4 | 23 |
| 2 | **I finished it yesterday — unfortunately, yesterday was last week. (65)** | **5** | **4** | **5** | **5** | **5** | **24** |
| 3 | The deadline moved without telling me, so I showed up at the old one holding flowers. (85) | 5 | 5 | 4 | 5 | 4 | 23 |
| 4 | I spent so long picking the perfect font that the deadline picked itself up and left. (86) | 5 | 5 | 4 | 5 | 4 | 23 |
| 5 | I dreamed I submitted it, woke up proud, and then my inbox disagreed. (72) | 5 | 4 | 4 | 5 | 5 | 23 |
| 6 | My toddler renamed the file 'poop' and I couldn't find it until the meeting ended. (80) | 5 | 5 | 4 | 5 | 4 | 23 |
| 7 | A pigeon flew into my office, stole the deadline, and hasn't returned my calls. (80) | 5 | 4 | 4 | 4 | 4 | 21 |
| 8 | I travelled back in time to warn myself, and past me ignored me too. (72) | 4 | 3 | 4 | 5 | 4 | 20 |
| 9 | My calendar and I had a disagreement, and the calendar won by forfeit. (73) | 5 | 4 | 3 | 5 | 5 | 22 |
| 10 | The deadline was in the email I marked as read without reading. (64) | 5 | 5 | 3 | 5 | 5 | 23 |
| 11 | I was so busy writing the excuse for missing the deadline that I missed the deadline. (84) | 5 | 4 | 4 | 5 | 4 | 22 |
| 12 | I made coffee to power through, then spent three hours perfecting the coffee. (79) | 5 | 5 | 3 | 5 | 4 | 22 |
| 13 | I finished it on time, then my laptop autocorrected the deadline to next Tuesday. (84) | 5 | 4 | 4 | 5 | 4 | 22 |
| 14 | My cat sat on the keyboard and submitted a 400-page novel about fish instead. (79) | 5 | 4 | 4 | 5 | 4 | 22 |
| 15 | Procrastination and I had a meeting about the deadline, and we rescheduled it. (80) | 5 | 4 | 4 | 5 | 5 | 23 |
| 16 | My laptop updated itself at 11:58, and by the time it woke up the deadline had left. (84) | 5 | 5 | 3 | 5 | 4 | 22 |
| 17 | I didn't miss the deadline — the deadline missed me, because I was never there. (79) | 4 | 3 | 4 | 5 | 5 | 21 |
| 18 | My grandma called, and you don't hang up on grandma — the deadline understands, probably. (88) | 5 | 5 | 3 | 5 | 4 | 22 |
| 19 | I submitted it to the wrong deadline, and that one was very happy with it. (75) | 5 | 4 | 4 | 5 | 5 | 23 |
| 20 | It rained, the Wi-Fi drowned, and my motivation floated away with it. (72) | 4 | 4 | 3 | 5 | 4 | 20 |
| 21 | I set a reminder for the deadline, then I snoozed the reminder, then I snoozed the snooze. (90) | 5 | 4 | 2 | 5 | 4 | 20 |
| 22 | The printer jammed, the IT guy quit, and the deadline watched it all happen. (78) | 5 | 4 | 3 | 5 | 4 | 21 |
| 23 | My code compiled at last — three minutes after the deadline filed for divorce. (80) | 5 | 4 | 3 | 5 | 4 | 21 |
| 24 | I was only twelve hours late; the report was just early for next week. (72) | 5 | 4 | 4 | 5 | 5 | 23 |
| 25 | My alarm went off, I hit snooze, and the snooze button filed a restraining order. (81) | 5 | 4 | 3 | 5 | 4 | 21 |

## Why the winner wins

**"I finished it yesterday — unfortunately, yesterday was last week." (65 chars, 24/25)**

- Criterion 1 (5): squarely an excuse for a missed deadline, one sentence.
- Criterion 2 (4): deadpan spoken voice; "yesterday was last week" is the
  specific detail. Not a 5 only because it is a quip rather than a literal
  excuse someone would offer a boss.
- Criterion 3 (5): the sharpest turn in the field — a logical impossibility
  delivered deadpan. No stock phrase, no pun, no cliché setup.
- Criterion 4 (5): lands instantly, no context needed.
- Criterion 5 (5): 65 chars, not one wasted word; also the shortest of the
  top cluster, which is the tie-break advantage (smaller text wins ties).

Runner-up: #6, the toddler who renamed the file 'poop' (23/25) — the most
concrete single visual gag and the strongest spoken voice, but its turn is
one notch weaker than the winner's impossible-time twist and it is 15 chars
longer. #1 (dog filed under 'snacks', 23/25) was rejected as the winner
despite the same score because its setup is the single most stock excuse in
the book ("dog ate my homework") and criterion 3 punishes stock phrases.

## Rejected clichés (never used)

"my dog ate my homework" (plain), "the Wi-Fi died", "my alarm didn't go off",
"traffic", "I was sick", "time zones", "my computer crashed", "I'll do it
tomorrow", "snooze button", "future me will handle it".

## Excluded — already submitted elsewhere

"I got stuck behind a funeral procession and it felt rude to overtake the
dead." — submitted 8 Dec 2026 for the 'Late Again' one-liner competition;
never reuse a line across competitions.

## Entry

- `main.py` writes the chosen excuse to `$MAKEFUN_OUTPUT_DIR/entry.txt`
  (default `/output/entry.txt`), reads it back, verifies byte equality and
  the 1–140 char gate. `--validate` checks the gate without writing.
- Deterministic: constant string, no randomness, no time, no network.
- README uses the badge template from requirements (ref d7ry1fct).
- License MIT. Repo owner azkamahvin88. Intended repo name:
  `best-excuse-wins-ff0b70e9-entry`.
- `.makefun/owner.json` names wallet
  7dqS1TvuGfbpASwj7L2z7w2fbtE2xK7Buh2VVCQ2ANsY.
