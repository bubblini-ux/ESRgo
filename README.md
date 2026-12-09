# ESRgo construction trades

108 trade and role entries organized by construction discipline.

- [Site & General Construction](trades/site-general-construction.md)
- [Carpentry Trades](trades/carpentry-trades.md)
- [Concrete & Masonry Trades](trades/concrete-masonry-trades.md)
- [Structural Trades](trades/structural-trades.md)
- [Electrical Trades](trades/electrical-trades.md)
- [Mechanical Trades](trades/mechanical-trades.md)
- [Plumbing Trades](trades/plumbing-trades.md)
- [Earthwork & Excavation Trades](trades/earthwork-excavation-trades.md)
- [Road & Civil Construction](trades/road-civil-construction.md)
- [Roofing Trades](trades/roofing-trades.md)
- [Building Envelope & Exterior Trades](trades/building-envelope-exterior-trades.md)
- [Interior Finish Trades](trades/interior-finish-trades.md)
- [Specialty Trades](trades/specialty-trades.md)

## Index

[TRADE_INDEX.md](TRADE_INDEX.md) maps every trade ID to its title and catalog
file. It is generated; regenerate or verify it from the repository root with
the commands below. From any other directory, pass the absolute path to
`scripts/generate_index.py` instead; the script resolves its paths from its
own location.

```sh
python3 scripts/generate_index.py          # regenerate TRADE_INDEX.md
python3 scripts/generate_index.py --check  # verify IDs and freshness
```

## Validating trade IDs

Each numbered entry in `trades/` (e.g. `12. Framing Carpenter`) is a stable
trade ID. IDs 1–108 must each appear exactly once across all files. Check this
with (Python 3 standard library only; works from any directory):

```sh
python3 scripts/check_trade_ids.py
```

It prints `OK` and exits 0 when the catalog is valid. Otherwise it exits 1 and
lists every gap (missing ID), duplicate ID (with `file:line` locations), and
out-of-range ID. Use `--expected-count N` after adding or removing entries.

The checker's own tests:

```sh
python3 -m unittest discover -s tests
```

## Contributing: trade IDs

### Where IDs are recorded

Each trade's ID is the number in front of its entry in the discipline file
under `trades/` (for example, `10. Rough Carpenter` in
[Carpentry Trades](trades/carpentry-trades.md) has ID `10`). There is no
separate ID registry. The discipline files are the only record. IDs are
whole numbers, they are unique across the whole catalog, and today they run
from `1` to `108` with no gaps, in the order of the links above.

### When IDs must be preserved

Treat an ID as permanent once it is merged, because other people and
systems may already refer to it.

- Do not renumber entries to reorder, regroup, or close gaps.
- Renaming a trade (fixing spelling or updating a title) keeps its ID.
- Moving a trade to a different discipline file keeps its ID. Move the whole
  line as it is.
- Never give an ID that was used before to a different trade, even if the
  original entry has been retired.

### Proposing additions

1. Open an issue or pull request that names the trade, the discipline file it
   belongs in, and why it is not already covered by an existing entry.
2. Give it the next unused ID: one higher than the highest ID ever issued,
   counting retired IDs. Do not fill a gap or reuse a retired number.
3. Add the entry at the end of its discipline file's list, even if that puts
   the numbers out of order within the file.
4. Update the entry count at the top of this README and the expected ID count in both scripts. Regenerate the index and run the ID check.

### Proposing retirements

1. Open an issue or pull request that names the ID and trade and gives the
   reason (for example, a duplicate or an obsolete role). If it duplicates
   another entry, name the ID that replaces it.
2. Keep the line in its file and mark it as retired instead of deleting it,
   for example `42. ~~Old Trade Name~~ (retired, see 17)`. This keeps the
   number reserved.
3. Leave all other IDs unchanged, and update the entry count at the top of
   this README so it counts only active entries. Regenerate the index and run the ID check.
