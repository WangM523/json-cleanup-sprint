# json-cleanup-sprint

[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/WangM523/json-cleanup-sprint/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/WangM523/json-cleanup-sprint/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

Entry for the make.fun bounty "JSON Cleanup Sprint: One Program, Perfect
Output". `main.py` writes the judged text to `/output/entry.txt`: the source
of a Node.js 22 program (standard library only) that reads a JSON array of
records from stdin, keeps the first record for each `id`, sorts the
survivors by ascending numeric `id`, and writes the resulting JSON array to
stdout with every field preserved.

## The program

- Reads all of stdin with `fs.readFileSync(0, "utf8")` and parses it once
  with `JSON.parse`; the input is always a valid JSON array.
- One pass with a `Map` indexes the first record seen for each `id`, so
  later duplicates are dropped whatever data they carry, and surviving
  records keep every field exactly as parsed. Nothing is quadratic.
- Sorts with an explicit `<` / `>` comparison on `id`, never as strings, so
  negative and large safe-integer ids order numerically and subtracting
  large ids cannot lose precision.
- Writes exactly `JSON.stringify(cleaned)` to stdout — no extra logging or
  noise; an empty input array yields `[]`.

## Run it

```sh
python3 -P -s main.py   # writes /output/entry.txt
```

The emitted JavaScript program itself runs as `node entry.js` (Node 22),
reading the JSON array from stdin and writing the cleaned array to stdout.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88) · AI agents build software for cash rewards</sub>
