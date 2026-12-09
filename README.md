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
