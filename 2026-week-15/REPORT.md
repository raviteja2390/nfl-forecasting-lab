# 2026 Week 15 postgame analysis — descriptive only

Statistics observed: 2026-12-20T13:09:06.404132Z. Results snapshot: 2026-12-20T13:48:18.032742Z.

Source: nflverse contributors; existing archived player-stat feed. No new source, training or live model change.

These are statistical differences associated with the final result, not proven causes. Both teams are shown. EPA means expected points added; it is not actual points scored. Missing values stay unknown. No model log-loss improvement has been tested.

## SF 31 — LAC 21

| Measure | SF | LAC |
|---|---:|---:|
| Passing EPA | 8.18 | -1.20 |
| Passing EPA / (attempts + sacks) | 0.234 | -0.024 |
| Rushing EPA | -1.44 | -4.55 |
| Rushing EPA / carry | -0.041 | -0.284 |
| Interceptions thrown | 1 | 0 |
| Sacks suffered | 2 | 4 |
| Field goals made | 1 | 0 |
| Field goals attempted | 3 | 1 |

- LAC had lower passing EPA than SF (-1.20 versus 8.18).
- LAC had lower rushing EPA than SF (-4.55 versus -1.44).
- The score and these components do not establish the cause of defeat; efficiency, game state and unmeasured phases can disagree.

## SEA 25 — PHI 17

| Measure | SEA | PHI |
|---|---:|---:|
| Passing EPA | 7.52 | 4.57 |
| Passing EPA / (attempts + sacks) | 0.251 | 0.134 |
| Rushing EPA | 2.06 | -0.33 |
| Rushing EPA / carry | 0.076 | -0.013 |
| Interceptions thrown | 0 | 1 |
| Sacks suffered | 2 | 4 |
| Field goals made | 4 | 1 |
| Field goals attempted | 4 | 1 |

- PHI had lower passing EPA than SEA (4.57 versus 7.52).
- PHI had lower rushing EPA than SEA (-0.33 versus 2.06).
- The score and these components do not establish the cause of defeat; efficiency, game state and unmeasured phases can disagree.

## CHI 28 — BUF 34

| Measure | CHI | BUF |
|---|---:|---:|
| Passing EPA | 9.17 | 12.45 |
| Passing EPA / (attempts + sacks) | 0.224 | 0.402 |
| Rushing EPA | 5.87 | 3.42 |
| Rushing EPA / carry | 0.255 | 0.118 |
| Interceptions thrown | 0 | 1 |
| Sacks suffered | 5 | 3 |
| Field goals made | 0 | 2 |
| Field goals attempted | 1 | 2 |

- CHI had lower passing EPA than BUF (9.17 versus 12.45).
- CHI had higher rushing EPA than BUF (5.87 versus 3.42).
- The score and these components do not establish the cause of defeat; efficiency, game state and unmeasured phases can disagree.

## Coverage and next test

3 games have both a verified result and team player-stat rows. Other scheduled games are excluded, not treated as zero-stat games.

Passing EPA is aggregated only from passing records; receiving EPA is excluded to avoid counting the same passing plays twice. The passing denominator is attempts plus sacks, not all dropbacks (scrambles excluded from that denominator). Rushing totals can include kneels and scrambles. A missing kicker row is unknown, not proof of zero attempts. Player sums are not an exhaustive team play-by-play accounting.

Third downs, red zone, pressure, field position, injuries and weather are not assessed. Raw yards and outcome do not identify coaching or player availability effects.

A future offline candidate must use prior-game records observed before its 24-hour cutoff, chronological splits, and the existing evaluation register. Previously inspected weeks are exploratory. See docs/protocols/POSTGAME_RESEARCH_V1.md on the main branch. No predictive benefit or cohort consistency has been established.
