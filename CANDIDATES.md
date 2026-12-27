# Candidates v2 — Two Drops Left

Skill: copywriter (25 candidates, clarity over cleverness, 5-pass edit)
+ eval-frameworks (rubric head-to-head sliced per judge criterion,
never aggregate-only; regression vs v1 baseline).

## 3x analysis

1. Criteria/judge: (1) passive-aggressive note taped to shared coffee
   machine about two drops in the pot; (2) instant laugh first read;
   (3) razor-sharp office satire, polite surface, sting every coworker
   recognises; (4) clear/tight, plain English, easy to picture taped
   above the pot; (5) specific/fresh, two drops = detail that cuts.
   Gate: /output/entry.txt UTF-8, 1-180 chars, one line.
2. Winning pattern / differentiation: v1 "Two drops left. Technically
   innocent, spiritually guilty." fell 599 -> 1049/1800. Diagnosis:
   abstract courtroom verdict; no polite surface (no thank you/please),
   no pot, no coffee, no next person, nothing to picture above the pot
   — weak on criteria 1, 3, 4 despite a neat phrase. v2 changes premise
   entirely: an impeccably polite thank-you note that stages the next
   coworker's scene (arrive, find two drops, brew their own) and ends
   on one concrete twist. Concrete scene + polite surface is the lever
   v1 never pulled.
3. Build weaknesses to avoid: stock phrases ("per my last email",
   hummingbird/thimble small-serving jokes, crime-scene), lecture
   endings ("please refill") that spend the punchline, jokes needing a
   second read, length for its own sake.

## The 25 (fresh premise families, written before judging)

1. Thank you for leaving two drops in the pot. The next person will
   brew their own, right after coffee's funeral.
2. Thanks for leaving two drops in the pot — just enough for the next
   person to confirm coffee used to live here.
3. Thanks for the two drops. The pot is now less a coffee machine,
   more a rumour with a heating element.
4. Thank you for the two drops in the pot: a generous tasting menu
   for whoever wanted a whole cup.
5. Whoever left two drops in the pot, thank you: the next cup is now
   a museum exhibit called Coffee, Formerly.
6. Thanks for leaving two drops in the pot. We have framed them as a
   memorial to the full cup you took.
7. Thank you for the two drops. The next person can now enjoy the
   aroma of a decision you almost finished.
8. Per the two drops in the pot: thank you for including the rest of
   us in the very end of your coffee.
9. Thanks for leaving two drops — enough for the next person to visit
   coffee's grave without bringing flowers.
10. Thank you for leaving two drops in the pot. Somewhere, a teaspoon
    just felt overqualified.
11. Thanks for the two drops in the pot. The next mug will be mostly
    optimism and hot water.
12. Whoever took the last cup and left two drops: lovely of you to
    leave us the trailer instead of the film.
13. Thank you for leaving two drops. It is not coffee anymore, it is
    coffee's forwarding address.
14. Thanks for the two drops in the pot — the next person gets to
    watch coffee exist, briefly.
15. Thank you for leaving two drops in the pot. We will tell the next
    person it was a group project.
16. Thanks for leaving two drops. Nothing says teamwork like letting
    the next person start from archaeology.
17. Whoever left two drops in the pot: thank you for the souvenir.
    The cup it came from must have been lovely.
18. Thank you for the two drops. The pot has retired; it just has not
    told the next person yet.
19. Thanks for leaving two drops in the pot — a serving size best
    enjoyed by one (1) ant.
20. Thank you for leaving two drops. The next person will now perform
    the ancient ritual known as making coffee.
21. Thanks for the two drops in the pot. Please direct all applause
    to whoever drank the rest.
22. Whoever left two drops: thank you for proving the pot can be both
    empty and technically occupied.
23. Thank you for leaving two drops in the pot. The next cup has been
    downgraded to a rumour.
24. Thanks for leaving two drops — just enough to season the next
    person's disappointment.
25. Thank you for the two drops in the pot. The next person sends
    their regards from the land of brewing their own.

## Head-to-head, sliced by criterion (eval-frameworks)

Shortlist on 1+4 (on-subject, pictured above the pot, one clean read):
1, 2, 3, 6. Cut: 5/13/23 need a beat to decode; 10/19 stock
small-serving; 8/15/21 spend words before the sting; 12/16/20 smile,
not laugh; 4/7/14/24/25 polite but soft landing.

- Criterion 2, instant laugh: 1 (funeral) and 3 (rumour with a heating
  element) land fastest; 2 is a dry smile; 6 needs "framed them"
  pictured, which wobbles.
- Criterion 3, polite sting: 1 and 2 open with a full "Thank you" —
  impeccably polite surface, culprit convicted by gratitude. 3 drops
  the thank-you into a machine joke; the culprit escapes.
- Criterion 5, fresh detail: coffee's funeral turns two drops into
  remains the next person must bury before brewing — specific, visual,
  and it smuggles in the real note's demand (brew your own) without
  lecturing. Heating element is fresh but about the machine, not the
  two drops.

Winner: 1, after the 5-pass edit (structure: thanks -> scene ->
funeral last; cuts: "small funeral" and "then" removed, 25% shorter
than first draft; clarity: plain words only; voice aloud: mildly
tired colleague, warm surface; power: funeral is the final word).

## Regression gate vs v1 (sliced, same rubric)

v1: "Two drops left. Technically innocent, spiritually guilty."
v2: candidate 1 above.

- 1 on-subject note: v2 names pot, next person, brewing — a note taped
  above the pot. v1 could be taped anywhere. v2.
- 2 instant laugh: v1's verdict is neat but abstract; funeral is a
  picture that lands in one read. v2.
- 3 polite sting: v2 "Thank you" is the passive-aggressive surface the
  brief demands; v1 has no politeness at all. v2.
- 4 clear/tight/pictured: both tight; only v2 is picturable. v2.
- 5 specific/fresh: v1's legal-defence turn is fresh, but generic to
  any almost-empty thing; funeral is cut from these two drops. v2.

v2 wins the gate on every slice; ship v2.

## 3x file review (before submit)

1. Compliance vs criteria/rules: one line, English, family-friendly,
   110 chars <= 180, names two drops + pot, polite surface, punchline
   last. Gate-checked by main.py validation + local run.
2. Entry-file contents: main.py hand-written this session, genuine
   second editing pass, writes exactly the shipped line to
   /output/entry.txt, read-back verified.
3. Package: README carries the 3 make.fun badges for this slug/repo,
   no placeholder; LICENSE MIT (OSI); CANDIDATES.md records method.

## Shipped line (110 chars, one line, ASCII)

Thank you for leaving two drops in the pot. The next person will brew their own, right after coffee's funeral.
