"""Entry program: writes the judged Node.js 22 source to /output/entry.txt.

The text is a self-contained JavaScript program (standard library only)
that reads a JSON array of records from stdin, keeps the first record
for each id, sorts the survivors by ascending numeric id, and writes
the resulting JSON array to stdout with every field preserved.
"""

import os

ENTRY = """\
// JSON cleanup: keep the first record per id, sort by id ascending.
const fs = require("node:fs");

// Input is always a valid JSON array on stdin.
const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass: index the first record for each id. Later duplicates
// are dropped, whatever data they carry; survivors keep all fields.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Sort numerically, never as strings, so negative and large
// safe-integer ids order correctly (< / > avoids subtraction
// precision loss on large ids).
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0,
);

// Write exactly the resulting JSON array (empty input array -> []).
process.stdout.write(JSON.stringify(cleaned));
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
