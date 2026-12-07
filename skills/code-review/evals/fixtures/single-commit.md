# Print quota: read-only repository capture

History on `quota` at capture time: `b19` → `c20` → `c21` (branch head). IDs denote fixed snapshots in this capture, not refs in the current checkout.

`c20` commit message: Count duplex sheets as two pages in the daily quota. References QUOTA-12: `submit` accepts a job when the page count is at most the remaining quota, including equality. Its timestamp behavior must not change. `CONTRIBUTING.md` requires snake_case for Python locals.

```python
# print_queue.py @ b19
def submit(job, remaining):
    pages = job.sheets
    if pages > remaining:
        return rejected()
    return queued(job, clock.now())
```

```python
# print_queue.py @ c20
def submit(job, remaining):
    pageCount = job.sheets * (2 if job.duplex else 1)
    if pageCount >= remaining:
        return rejected()
    return queued(job, clock.now())
```

`c21` independently changes the last line to `return queued(job, None)`. The public `POST /print` endpoint passes the account's remaining quota to `submit` and returns the result directly. No later commit is part of c20.
