# PDF worker: read-only PR capture

The patch is `p50` → `p51` (fixed snapshots). PDF-24: malformed PDFs should not retry; a retryable error can carry `retry_after = 0` for immediate rescheduling or `None` for no retry. `pdf_worker.handle` is the queue consumer, and returning without `reschedule` acknowledges the job.

```python
# pdf_worker.py @ p50
if err.retry_after is not None:
    reschedule(job, err.retry_after)
```

```python
# pdf_worker.py @ p51 (patched retry guard)
if not err.malformed and err.retry_after:
    reschedule(job, err.retry_after)
```

Existing preview thread:
- Reviewer: “Could moving `render_preview` release the preview lease before rendering finishes?”
- Author: “The preview route still holds the lease around the full awaited call; only the renderer moved files.”

```python
# preview_routes.py @ p51; unchanged from p50
async def preview(request):
    async with lease_for(request.document_id):
        return await render_preview(request.document_id)
```

The renderer remains an awaited coroutine and returns the completed preview. Internal notes attached to the capture: formatter clean; 18 tests passed in a local Python 3.12 environment; no reproduction run was recorded. Those checks did not exercise the zero-delay guard in the queue consumer.
