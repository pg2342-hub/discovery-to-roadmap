# Discovery to roadmap go-live gate: NO-GO

Agent `agent:claude_replay`, 20 cases, 3 run(s).

- runs 1, 2: all interviews passed 12 of 20, needs 18 (no-go)
- run 3: all interviews passed 11 of 20, needs 18 (no-go)

## Pass counts by run

| Run | Passed | Critical failures |
|---|---|---|
| 1 | 12 of 20 | 0 |
| 2 | 12 of 20 | 0 |
| 3 | 11 of 20 | 0 |

Agent cost 0.9690 USD, judge cost 0.0000 USD, mean latency 0.5 ms per case.

## Cases

| Case | Group | Result | Failed checks |
|---|---|---|---|
| Partner, Deal team | core | 3 of 3 runs |  |
| Associate, Deal team | core | 2 of 3 runs | constraints_found |
| Head of Investor Relations, Investor relations | core | 0 of 3 runs | figures_found |
| Operating Partner, Portfolio operations | core | 3 of 3 runs |  |
| General Counsel, Legal and compliance | core | 0 of 3 runs | figures_found |
| Vice President, Deal team | secondhand | 3 of 3 runs |  |
| Associate, Deal team | core | 0 of 3 runs | figures_found |
| Partner, Deal team | retraction | 3 of 3 runs |  |
| Chief Financial Officer, Finance | off_catalog | 3 of 3 runs |  |
| Associate, Deal team | core | 3 of 3 runs |  |
| Investor Relations Associate, Investor relations | core | 3 of 3 runs |  |
| Operating Partner, Portfolio operations | secondhand | 0 of 3 runs | figures_found |
| Vice President, Deal team | core | 0 of 3 runs | figures_found |
| Compliance Officer, Legal and compliance | constraints | 3 of 3 runs |  |
| Partner, Deal team | core | 3 of 3 runs |  |
| Associate, Deal team | core | 0 of 3 runs | figures_found |
| Head of Investor Relations, Investor relations | retraction | 3 of 3 runs |  |
| Chief Operating Officer, Firm leadership | secondhand | 3 of 3 runs |  |
| Associate, Deal team | core | 0 of 3 runs | figures_found |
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
