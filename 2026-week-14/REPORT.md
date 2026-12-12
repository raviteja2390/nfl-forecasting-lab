# 2026 Week 14 postgame analysis — descriptive only

Statistics observed: 2026-12-12T05:08:17.859841Z. Results snapshot: 2026-12-12T23:22:43.442436Z.

Source: nflverse contributors; existing archived player-stat feed. No new source, training or live model change.

These are statistical differences associated with the final result, not proven causes. Both teams are shown. EPA means expected points added; it is not actual points scored. Missing values stay unknown. No model log-loss improvement has been tested.

## MIN 10 — NE 9

| Measure | MIN | NE |
|---|---:|---:|
| Passing EPA | -2.56 | -10.83 |
| Passing EPA / (attempts + sacks) | -0.064 | -0.301 |
| Rushing EPA | -8.31 | -4.66 |
| Rushing EPA / carry | -0.332 | -0.203 |
| Interceptions thrown | 2 | 2 |
| Sacks suffered | 2 | 3 |
| Field goals made | 1 | 3 |
| Field goals attempted | 1 | 3 |

- NE had lower passing EPA than MIN (-10.83 versus -2.56).
- NE had higher rushing EPA than MIN (-4.66 versus -8.31).
- The score and these components do not establish the cause of defeat; efficiency, game state and unmeasured phases can disagree.

## Coverage and next test

1 games have both a verified result and team player-stat rows. Other scheduled games are excluded, not treated as zero-stat games.

Passing EPA is aggregated only from passing records; receiving EPA is excluded to avoid counting the same passing plays twice. The passing denominator is attempts plus sacks, not all dropbacks (scrambles excluded from that denominator). Rushing totals can include kneels and scrambles. A missing kicker row is unknown, not proof of zero attempts. Player sums are not an exhaustive team play-by-play accounting.

Third downs, red zone, pressure, field position, injuries and weather are not assessed. Raw yards and outcome do not identify coaching or player availability effects.

A future offline candidate must use prior-game records observed before its 24-hour cutoff, chronological splits, and the existing evaluation register. Previously inspected weeks are exploratory. See docs/protocols/POSTGAME_RESEARCH_V1.md on the main branch. No predictive benefit or cohort consistency has been established.
