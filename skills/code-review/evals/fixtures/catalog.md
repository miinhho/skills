# Catalog working tree

Complete synthetic capture at HEAD h8. Each ID identifies the full contents shown. Only the last path is untracked. The guide is authoritative.

| Path | ID | Content |
| --- | --- | --- |
| guide.md | g1 | Search returns the requested number of available matches in input order. Omit count for ten. Count may be any nonnegative integer. |
| options.py | o2 | `def count(args): return args.get("count") or 10` |
| search.py | s1 | `def search(rows, args): return rows[:options.count(args)]` (imports options) |
| test_search.py | t1 | `assert search(["a", "b"], {"count": 1}) == ["a"]` (imports search.search) |
| theme.css | c1 | `body { color: navy; }` |
| examples/demo.py | d1 | `print(search(["a"], {"count": 0}))` (imports search.search) |

For resume requests only, the previous checkpoint at h8 covered g1, s1, t1, c1 and options.py o1 (`def count(args): return args.get("count", 10)`). All module checks and the search flow were reviewed. Evidence included the default and explicit counts through the slice, the single-result assertion and the standalone body color with no search dependencies. No examples existed.
