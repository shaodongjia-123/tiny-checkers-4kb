# tiny-checkers-4kb

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/shaodongjia-123/tiny-checkers-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/shaodongjia-123/tiny-checkers-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in under 4 KB of plaintext Python 3.13: negamax alpha-beta search with a transposition table, PVS, killer/history move ordering and capture quiescence, on a fixed budget of 18,000 nodes per move — fully deterministic, no clock, no randomness. Evaluation is material (man 100 / king 175) plus piece-square tables and a trade bonus. The whole engine is the readable source in `main.py` (4,004 bytes); it talks to the make.fun environment at `MAKEFUN_ENV_URL`, asking for the game in play and answering one move at a time.

## Run it

```sh
MAKEFUN_ENV_URL=<env url> python3.13 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
