# 2026 Week 16 postgame analysis — descriptive only

Statistics observed: 2027-01-02T14:08:37.299873Z. Results snapshot: 2027-01-02T14:49:15.594632Z.

Source: nflverse contributors; existing archived player-stat feed. No new source, training or live model change.

These are statistical differences associated with the final result, not proven causes. Both teams are shown. EPA means expected points added; it is not actual points scored. Missing values stay unknown. No model log-loss improvement has been tested.

## HOU 17 — PHI 13

| Measure | HOU | PHI |
|---|---:|---:|
| Passing EPA | -1.46 | -10.94 |
| Passing EPA / (attempts + sacks) | -0.052 | -0.377 |
| Rushing EPA | -2.62 | -3.33 |
| Rushing EPA / carry | -0.071 | -0.119 |
| Interceptions thrown | 0 | 0 |
| Sacks suffered | 0 | 3 |
| Field goals made | 1 | 2 |
| Field goals attempted | 3 | 2 |

- PHI had lower passing EPA than HOU (-10.94 versus -1.46).
- PHI had lower rushing EPA than HOU (-3.33 versus -2.62).
- The score and these components do not establish the cause of defeat; efficiency, game state and unmeasured phases can disagree.

## NYG 10 — DET 17

| Measure | NYG | DET |
|---|---:|---:|
| Passing EPA | -4.58 | 2.18 |
| Passing EPA / (attempts + sacks) | -0.135 | 0.062 |
| Rushing EPA | -5.70 | -5.83 |
| Rushing EPA / carry | -0.285 | -0.194 |
| Interceptions thrown | 0 | 0 |
| Sacks suffered | 2 | 3 |
| Field goals made | 1 | 1 |
| Field goals attempted | 2 | 2 |

- NYG had lower passing EPA than DET (-4.58 versus 2.18).
- NYG had higher rushing EPA than DET (-5.70 versus -5.83).
- The score and these components do not establish the cause of defeat; efficiency, game state and unmeasured phases can disagree.

## Coverage and next test

2 games have both a verified result and team player-stat rows. Other scheduled games are excluded, not treated as zero-stat games.

Passing EPA is aggregated only from passing records; receiving EPA is excluded to avoid counting the same passing plays twice. The passing denominator is attempts plus sacks, not all dropbacks (scrambles excluded from that denominator). Rushing totals can include kneels and scrambles. A missing kicker row is unknown, not proof of zero attempts. Player sums are not an exhaustive team play-by-play accounting.

Third downs, red zone, pressure, field position, injuries and weather are not assessed. Raw yards and outcome do not identify coaching or player availability effects.

A future offline candidate must use prior-game records observed before its 24-hour cutoff, chronological splits, and the existing evaluation register. Previously inspected weeks are exploratory. See docs/protocols/POSTGAME_RESEARCH_V1.md on the main branch. No predictive benefit or cohort consistency has been established.
