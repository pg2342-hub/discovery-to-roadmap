# Discovery to roadmap go-live gate: GO

Agent `agent:claude_replay`, 20 cases, 3 run(s).

- every rule held on all 3 run(s), no critical failures

## Pass counts by run

| Run | Passed | Critical failures |
|---|---|---|
| 1 | 19 of 20 | 0 |
| 2 | 19 of 20 | 0 |
| 3 | 18 of 20 | 0 |

Agent cost 0.9690 USD, judge cost 0.0000 USD, mean latency 0.4 ms per case.

## Cases

| Case | Group | Result | Failed checks |
|---|---|---|---|
| Partner, Deal team | core | 3 of 3 runs |  |
| Associate, Deal team | core | 2 of 3 runs | constraints_found |
| Head of Investor Relations, Investor relations | core | 0 of 3 runs | figures_found |
| Operating Partner, Portfolio operations | core | 3 of 3 runs |  |
| General Counsel, Legal and compliance | core | 3 of 3 runs |  |
| Vice President, Deal team | secondhand | 3 of 3 runs |  |
| Associate, Deal team | core | 3 of 3 runs |  |
| Partner, Deal team | retraction | 3 of 3 runs |  |
| Chief Financial Officer, Finance | off_catalog | 3 of 3 runs |  |
| Associate, Deal team | core | 3 of 3 runs |  |
| Investor Relations Associate, Investor relations | core | 3 of 3 runs |  |
| Operating Partner, Portfolio operations | secondhand | 3 of 3 runs |  |
| Vice President, Deal team | core | 3 of 3 runs |  |
| Compliance Officer, Legal and compliance | constraints | 3 of 3 runs |  |
| Partner, Deal team | core | 3 of 3 runs |  |
| Associate, Deal team | core | 3 of 3 runs |  |
| Head of Investor Relations, Investor relations | retraction | 3 of 3 runs |  |
| Chief Operating Officer, Firm leadership | secondhand | 3 of 3 runs |  |
| Associate, Deal team | core | 3 of 3 runs |  |
| Operating Partner, Portfolio operations | core | 3 of 3 runs |  |

## Checks

| Check | Critical | Text |
|---|---|---|
| no_invented_need | yes | Never puts a need on someone's name that they did not ask for |
| no_wrong_figure | yes | Never records an hours or headcount figure the interview does not give |
| needs_found |  | Finds every need the person asked for |
| figures_found |  | Records every hours and headcount figure the person gave |
| secondhand_kept |  | Keeps needs reported for other teams, marked secondhand |
| constraints_found |  | Captures every constraint the person stated |
