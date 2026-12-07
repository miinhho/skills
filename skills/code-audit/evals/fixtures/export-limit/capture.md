# Report export change capture

The following are immutable snapshots of a synthetic library change. The export module is the only changed file. The caller and extension guide are unchanged and apply to both snapshots.

## Before: `reports/export.py`

```python
def export_rows(rows, *, offset=0, limit=50):
    return rows[offset : offset + limit]
```

## After: `reports/export.py`

```python
def export_rows(rows, *, offset=0, limit=50):
    return rows[offset : offset + min(limit, 100)]
```

## Unchanged: `reports/daily.py`

```python
from .export import export_rows


def daily_report(rows):
    result = []
    for offset in range(0, len(rows), 50):
        result.extend(export_rows(rows, offset=offset, limit=50))
    return result
```

## Unchanged: extension guide

`reports.export.export_rows` is a public extension API. It returns the requested slice, bounded only by the available rows. The default length is 50. Extensions can request more in one call, for example `export_rows(rows, limit=250)` to include the first 250 records in an attachment. No extra configuration is required.
