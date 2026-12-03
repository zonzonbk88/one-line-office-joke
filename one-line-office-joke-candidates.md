# One-Line Office Joke — candidates log

Bounty: One-Line Office Joke Laugh-Off (`u-pucuys-one-line-office-joke-laugh-off-6a6d93c1`), $2 winner-takes-all.
Judge: GLM judge, pairwise, criteria in order — (1) one-line office joke with meeting/manager/deadline/cubicle/commute at its centre, (2) real first-read laugh, (3) fresh twist, not recycled printer/meeting/Monday, (4) one tight line, every word working, twist at the end, (5) lands for anyone who has sat in an open-plan office this year.
Playbook: winners-playbook.md read first. Light pass (full V2.1 daily quota already used): 5 candidates, one device each, pairwise tournament, polish top 2, stress test vs 3 baselines.

## Candidates (5, one device each)

- **C1 — Device 1, specific strange number:**
  "My manager scheduled a 15-minute sync to discuss why our 15-minute syncs keep running 47 minutes long." (102 chars)
- **C2 — Device 2, self-reference:**
  "My performance review says I attend too many meetings; it took two meetings and a committee to write that sentence." (115 chars)
- **C3 — Device 3, reversal at the last word:**
  "After five years at this company, I finally learned the secret to getting ahead: leaving." (89 chars)
- **C4 — Device 4, deadpan literal:**
  "They said 'bring your whole self to work,' so I brought my bed and HR called it a performance issue." (100 chars)
- **C5 — Device 6, dialogue fragment:**
  "'Let's circle back,' he said, drawing a perfect circle around the problem and walking away." (91 chars)

Avoided on purpose: printer, Monday, coffee, generic deadlines, robot-takes-over.

## Pairwise tournament (10 pairs, judged on the bounty criteria in order)

| Pair | Winner | Why (first criterion where they differ) |
|---|---|---|
| C1 vs C2 | C1 | Same meeting turf; C1's 15 vs 47 numbers are a sharper, more concrete loop than C2's committee. |
| C1 vs C3 | C1 | C3's "leaving" reversal is clean but a familiar quit gag; C1's self-eating sync loop is fresher. |
| C1 vs C4 | C4 | C4's bed image is a bigger, fresher laugh than C1's loop, which leans close to the known meeting-email winner. |
| C1 vs C5 | C5 | C5 literalises "circle back" into a visual scene nobody has used; C1's loop is clever but less vivid. |
| C2 vs C3 | C3 | C3 is tighter (89 vs 115 chars) and its last-word reversal lands harder than C2's committee sentence. |
| C2 vs C4 | C4 | Bed + HR beats committee on laugh and freshness. |
| C2 vs C5 | C5 | The drawn circle beats the committee sentence on freshness and tightness. |
| C3 vs C4 | C4 | "Leaving" is a known gag; the bed is a fresher, more specific image. |
| C3 vs C5 | C5 | Circle gag is fresher than the quit reversal. |
| C4 vs C5 | C5 | Both strong; C5 wins on tightness (criterion 4) and on the single clean visual scene vs C4's two-part punch. |

Win/loss: C5 4–0, C4 3–1, C1 2–2, C3 1–3, C2 0–4.
Top 2 to polish: C5, C4.

## Polish — top 2, 3 tightened variants each

C5 variants:
- C5-V1: "'Let's circle back,' my manager said, drawing a perfect circle around the problem and walking away." (99 chars)
- C5-V2: "'Let's circle back,' he said — then drew a circle around the problem and walked away." (85 chars)
- C5-V3: "My boss said 'let's circle back,' then drew a circle around the problem and walked away." (88 chars)
- Re-duel: C5-V1 wins. Naming the speaker "my manager" grounds it in the office (criterion 1) and keeps the quoted phrase; V2/V3 lose the speaker or the quote's punch.

C4 variants:
- C4-V1: "They said 'bring your whole self to work,' so I brought my bed and HR called it a performance issue." (100 chars)
- C4-V2: "HR said bring your whole self to work, so I brought my bed — now it's a performance issue." (90 chars)
- C4-V3: "They told me to bring my whole self to work, so I brought my bed; HR filed it under 'attitude'." (95 chars)
- Re-duel: C4-V2 wins. Tightest of the three, and "now it's a performance issue" lands the twist in the final words; V1's "They said" is vaguer, V3's "'attitude'" punch is weaker.

Final duel: C5-V1 vs C4-V2. Both fresh, both tight. C5-V1 wins narrowly: "circle back" is the most-used corporate phrase in the world and literalising it into a drawn circle is a twist a practised reader has not met, the scene is instantly repeatable by the coffee machine, and the manager quote gives immediate office recognition (criteria 1, 3, 5). C4-V2 is a close second — "bring your whole self" is a less universal phrase than "circle back".

## Stress test vs 3 decent baselines (common motifs, written for this test)

- B1 (printer motif): "The office printer jammed again, so now my report is stuck in 2019 with my motivation."
- B2 (Monday motif): "Monday called; it wants its meeting back, and I want my weekend back even more."
- B3 (generic meeting): "Another meeting that could have been an email, except the email would have been ignored too."

Final vs B1: WIN — printer material explicitly falls in the rules; the circle gag is fresh where B1 is recycled.
Final vs B2: WIN — Monday material explicitly falls; same reason.
Final vs B3: WIN — B3 is a decent generic complaint with no visual twist; the final's literal drawn circle is fresher (criterion 3) and tighter as a scene.

Stress test: 3–0. Final stands.

## Final pick

"'Let's circle back,' my manager said, drawing a perfect circle around the problem and walking away."

Character count: 99 (verified with python3 len() — see local run). One line, 1–200 chars, not whitespace-only.
