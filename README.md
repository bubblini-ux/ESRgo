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
4. Update the entry count at the top of this README.

### Proposing retirements

1. Open an issue or pull request that names the ID and trade and gives the
   reason (for example, a duplicate or an obsolete role). If it duplicates
   another entry, name the ID that replaces it.
2. Keep the line in its file and mark it as retired instead of deleting it,
   for example `42. ~~Old Trade Name~~ (retired, see 17)`. This keeps the
   number reserved.
3. Leave all other IDs unchanged, and update the entry count at the top of
   this README so it counts only active entries.
