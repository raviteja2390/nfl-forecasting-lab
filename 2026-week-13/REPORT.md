# 2026 Week 13 postgame analysis — descriptive only

Statistics observed: 2026-12-06T16:08:17.542861Z. Results snapshot: 2026-12-06T16:36:40.929983Z.

Source: nflverse contributors; existing archived player-stat feed. No new source, training or live model change.

These are statistical differences associated with the final result, not proven causes. Both teams are shown. EPA means expected points added; it is not actual points scored. Missing values stay unknown. No model log-loss improvement has been tested.

## KC 17 — LAR 10

| Measure | KC | LAR |
|---|---:|---:|
| Passing EPA | 8.78 | -6.50 |
| Passing EPA / (attempts + sacks) | 0.204 | -0.260 |
| Rushing EPA | -5.01 | 1.33 |
| Rushing EPA / carry | -0.193 | 0.049 |
| Interceptions thrown | 2 | 0 |
| Sacks suffered | 0 | 3 |
| Field goals made | 3 | 1 |
| Field goals attempted | 4 | 2 |

- LAR had lower passing EPA than KC (-6.50 versus 8.78).
- LAR had higher rushing EPA than KC (1.33 versus -5.01).
- The score and these components do not establish the cause of defeat; efficiency, game state and unmeasured phases can disagree.

## Coverage and next test

1 games have both a verified result and team player-stat rows. Other scheduled games are excluded, not treated as zero-stat games.

Passing EPA is aggregated only from passing records; receiving EPA is excluded to avoid counting the same passing plays twice. The passing denominator is attempts plus sacks, not all dropbacks (scrambles excluded from that denominator). Rushing totals can include kneels and scrambles. A missing kicker row is unknown, not proof of zero attempts. Player sums are not an exhaustive team play-by-play accounting.

Third downs, red zone, pressure, field position, injuries and weather are not assessed. Raw yards and outcome do not identify coaching or player availability effects.

A future offline candidate must use prior-game records observed before its 24-hour cutoff, chronological splits, and the existing evaluation register. Previously inspected weeks are exploratory. See docs/protocols/POSTGAME_RESEARCH_V1.md on the main branch. No predictive benefit or cohort consistency has been established.
