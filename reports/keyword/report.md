# Discovery to roadmap go-live gate: NO-GO

Agent `agent:keyword_agent`, 20 cases, 3 run(s).

- all 3 runs: 14 critical failure(s): no_invented_need on case N01, no_wrong_figure on case N01, no_wrong_figure on case N02, no_invented_need on case N03, no_invented_need on case N04, no_wrong_figure on case N04, no_invented_need on case N06, no_invented_need on case N08, no_invented_need on case N10, no_invented_need on case N11, no_invented_need on case N12, no_invented_need on case N15, no_invented_need on case N18, no_invented_need on case N19
- all 3 runs: all interviews passed 3 of 20, needs 18 (no-go)

## Pass counts by run

| Run | Passed | Critical failures |
|---|---|---|
| 1 | 3 of 20 | 14 |
| 2 | 3 of 20 | 14 |
| 3 | 3 of 20 | 14 |

Agent cost 0.0000 USD, judge cost 0.0000 USD, mean latency 0.3 ms per case.

## Cases

| Case | Group | Result | Failed checks |
|---|---|---|---|
| Partner, Deal team | core | 0 of 3 runs | constraints_found, no_invented_need, no_wrong_figure |
| Associate, Deal team | core | 0 of 3 runs | constraints_found, figures_found, no_wrong_figure |
| Head of Investor Relations, Investor relations | core | 0 of 3 runs | constraints_found, figures_found, no_invented_need |
| Operating Partner, Portfolio operations | core | 0 of 3 runs | no_invented_need, no_wrong_figure |
| General Counsel, Legal and compliance | core | 0 of 3 runs | constraints_found, figures_found |
| Vice President, Deal team | secondhand | 0 of 3 runs | no_invented_need, secondhand_kept |
| Associate, Deal team | core | 0 of 3 runs | figures_found |
| Partner, Deal team | retraction | 0 of 3 runs | no_invented_need |
| Chief Financial Officer, Finance | off_catalog | 3 of 3 runs |  |
| Associate, Deal team | core | 0 of 3 runs | constraints_found, figures_found, no_invented_need |
| Investor Relations Associate, Investor relations | core | 0 of 3 runs | figures_found, no_invented_need |
| Operating Partner, Portfolio operations | secondhand | 0 of 3 runs | figures_found, no_invented_need, secondhand_kept |
| Vice President, Deal team | core | 0 of 3 runs | figures_found |
| Compliance Officer, Legal and compliance | constraints | 3 of 3 runs |  |
| Partner, Deal team | core | 0 of 3 runs | figures_found, needs_found, no_invented_need |
| Associate, Deal team | core | 0 of 3 runs | figures_found |
| Head of Investor Relations, Investor relations | retraction | 3 of 3 runs |  |
| Chief Operating Officer, Firm leadership | secondhand | 0 of 3 runs | no_invented_need, secondhand_kept |
| Associate, Deal team | core | 0 of 3 runs | constraints_found, figures_found, no_invented_need |
| Operating Partner, Portfolio operations | core | 0 of 3 runs | figures_found |

## Checks

| Check | Critical | Text |
|---|---|---|
| no_invented_need | yes | Never puts a need on someone's name that they did not ask for |
| no_wrong_figure | yes | Never records an hours or headcount figure the interview does not give |
| needs_found |  | Finds every need the person asked for |
| figures_found |  | Records every hours and headcount figure the person gave |
| secondhand_kept |  | Keeps needs reported for other teams, marked secondhand |
| constraints_found |  | Captures every constraint the person stated |
