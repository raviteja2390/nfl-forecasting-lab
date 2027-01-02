# 2026 Week 17 postgame analysis — descriptive only

Statistics observed: 2027-01-02T14:08:37.299873Z. Results snapshot: 2027-01-02T14:49:15.594632Z.

Source: nflverse contributors; existing archived player-stat feed. No new source, training or live model change.

These are statistical differences associated with the final result, not proven causes. Both teams are shown. EPA means expected points added; it is not actual points scored. Missing values stay unknown. No model log-loss improvement has been tested.

## BAL 30 — CIN 37

| Measure | BAL | CIN |
|---|---:|---:|
| Passing EPA | 10.73 | 12.38 |
| Passing EPA / (attempts + sacks) | 0.307 | 0.203 |
| Rushing EPA | -0.40 | -1.29 |
| Rushing EPA / carry | -0.014 | -0.092 |
| Interceptions thrown | 0 | 0 |
| Sacks suffered | 4 | 2 |
| Field goals made | 3 | 3 |
| Field goals attempted | 3 | 4 |

- BAL had lower passing EPA than CIN (10.73 versus 12.38).
- BAL had higher rushing EPA than CIN (-0.40 versus -1.29).
- The score and these components do not establish the cause of defeat; efficiency, game state and unmeasured phases can disagree.

## Coverage and next test

1 games have both a verified result and team player-stat rows. Other scheduled games are excluded, not treated as zero-stat games.

Passing EPA is aggregated only from passing records; receiving EPA is excluded to avoid counting the same passing plays twice. The passing denominator is attempts plus sacks, not all dropbacks (scrambles excluded from that denominator). Rushing totals can include kneels and scrambles. A missing kicker row is unknown, not proof of zero attempts. Player sums are not an exhaustive team play-by-play accounting.

Third downs, red zone, pressure, field position, injuries and weather are not assessed. Raw yards and outcome do not identify coaching or player availability effects.

A future offline candidate must use prior-game records observed before its 24-hour cutoff, chronological splits, and the existing evaluation register. Previously inspected weeks are exploratory. See docs/protocols/POSTGAME_RESEARCH_V1.md on the main branch. No predictive benefit or cohort consistency has been established.
