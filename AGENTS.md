# AGENTS.md

Research project on Erdős Problem #1100(iii): the growth of g(k), the most coprime neighbouring divisors of a squarefree number with k prime factors.

## Docs

- [README.md](README.md): public write-up. Results, checks, how to reproduce, AI disclosure.
- [RESEARCH.md](RESEARCH.md): full research log, kept in time order. Problem choice, sources, failed attempts, review, submission status, next step. Early sections hold ideas that later sections retract. Read to the end.

## Working here

- Exact checks: `python3 verify.py witnesses.json` (standard library only).
- Search and automaton code needs the venv: `python3 -m venv .venv && .venv/bin/pip install numpy numba scipy`.
- Search output goes in `runs/`.
- Add new findings and failed attempts to the end of RESEARCH.md. Keep README.md limited to claims that have been checked.
- Public text has no em dashes.
- Commit and push straight to main.
