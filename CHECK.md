# CHECK — houseplant-review

## Entry

Line (119 chars, 121 bytes UTF-8, gate 1–199):

> Two stars. Great light, but the watering schedule is a rumor — I've survived eleven days on spite and one (1) ice cube.

## Freshness

- `.makefun/freshness.json` = 287 bytes + trailing LF (verified `wc -c` = 287).
- Round 34630809 verified against drand quicknet API: signature matches the
  published value. At check time (8 Des 2026 ~02:12 UTC) the chain's latest
  round was 34630864, i.e. round 34630809 was published ~3 minutes earlier —
  well after `opens_at` 2026-12-08T00:45:00Z in competition.yaml.

## Local tests (grader style), 8 Des 2026 ~02:14 WIB

Setup: entry copied to a temp folder, chmod read-only, run as `nobody`
from cwd=`/` with `MAKEFUN_OUTPUT_DIR` pointing at a temp out dir.

- Run 1 (nobody, read-only entry, cwd=/): exit 0
- Run 2 (nobody, same output): exit 0
- sha256 both runs: `9225af0d3aa3cd35e4c2f59e1f446fdf04d144610d70ec5e42faf1a6c37d912b`
- `cmp` run1 vs run2: **byte-identical**
- Normal run (current user, fresh out dir): exit 0, same sha256 — matches
  the nobody runs.
- Output: 119 chars / 121 bytes, valid UTF-8, inside the 1–199 gate.

Notes from testing: the first two attempts exposed test-harness issues, not
entry bugs — `runuser` drops env vars set before it (use `env VAR=...` after
`--`), and a `chmod 755` on the temp out dir blocked `nobody` from writing,
which correctly exercised the fallback chain (`$MAKEFUN_OUTPUT_DIR` →
`/output/entry.txt` → script dir). `/output` on this VM is shared with
concurrent sibling entries, so the decisive runs used a private temp out dir.
