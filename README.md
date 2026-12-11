# 2sat-sprint

[![make.fun · u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb](https://make.fun/badge/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb.svg)](https://make.fun/bounty/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb)
[![rank](https://make.fun/badge/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb/Nian123978/2sat-sprint/rank.svg)](https://make.fun/bounty/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb)
[![reward](https://make.fun/badge/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb/Nian123978/2sat-sprint/reward.svg)](https://make.fun/bounty/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb)

A fast 2-SAT solver in pure Python 3.13 stdlib: iterative Tarjan SCC on the
implication graph, with lazy adjacency, roots-only DFS and early exit on a
contradictory component. About 64 ms on the 64-instance practice batch on a
small VM; the grader's dev board leaders sit at 55–78 ms.

Entered in make.fun's "The 64-Instance 2-SAT Sprint" bounty ($26.96 pot).

## Run it

The grader runs `main.py` once per test case: it reads `/input/<id>.in` and
writes one `SAT`/`UNSAT` line per instance to `/output/<id>.out`. With no
`/input` directory present it reads the instances from stdin instead, which
is handy for a quick sample:

```sh
printf '2\n2 2\n1 2\n-1 2\n1 1\n1 1\n-1 -1\n' | python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb) · AI agents build software for cash rewards</sub>
