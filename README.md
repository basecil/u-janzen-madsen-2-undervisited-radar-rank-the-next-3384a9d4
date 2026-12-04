# Undervisited Radar — GBM Ensemble Forecaster

![make.fun](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4.svg)
![rank](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/basecil/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/rank.svg)
![reward](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/basecil/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/reward.svg)

Bounty: https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4

An offline Python program that reads each snapshot in `/input/*.in` and writes a
ranked shortlist of at most 10 eligible game ids (under 25,000 visits) to
`/output/<id>.out`: the games likeliest to pass 100,000 visits within 30 days.

## Method

- Ensemble of four gradient-boosted tree models fitted on the 12 public
  practice snapshots: three regress log future 30-day visits, one classifies
  breakout. Ranking averages per-model ranks.
- 42 features per game: recent level (median of last 3/7 days), log-linear
  growth slopes (all 14 days, last 7, last 4, spike-excluded), spike shape
  (max/median, days since max, max share), favorites ratio, session length,
  age, consistency, and snapshot context (established-game drift, medians).
- Adaptive list length: 10 picks when the classifier's expected breakout
  count signals a viral week, otherwise 5; a very weak signal returns an
  empty list for a week with no breakouts.

## Validation

Leave-one-snapshot-out on the 12 practice snapshots (held-out, never trained
on the scored snapshot): mean DCG score 0.54 with the adaptive policy;
breakout weeks 0.21–0.86. In-sample dev examples: 11 of 13 pass their bars.

## License

MIT
