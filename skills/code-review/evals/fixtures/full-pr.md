# Upload limits: read-only PR capture

```
b00 ── u20 (main; current PR base) ──┐
  └── p10 (PDF-specific limit) ───── m30 (PR head; parents p10, u20)
```

PR description / UPLOAD-31: Respect `pdf_limit_kib` for PDF uploads. `Upload.size` is bytes. A PDF at or below the configured limit must be accepted; other media must keep the general limit. Project conventions require named units in configuration; the supplied snippets show the entire relevant paths. IDs denote immutable snapshots in this capture.

```python
# limits.py @ b00
def allowed(upload, cfg):
    return upload.size <= cfg.limit_bytes
```

```python
# limits.py @ p10
def allowed(upload, cfg):
    limit_bytes = cfg.pdf_limit_kib * 1024 if upload.kind == 'pdf' else cfg.limit_bytes
    return upload.size <= limit_bytes
```

```python
# limits.py @ u20
def allowed(upload, cfg):
    return upload.size <= cfg.limit_kib * 1024
```

`u20` also changes `banner.txt` from `Storage Console` to `Warehouse Console`; `m30` inherits the file unchanged.

```python
# limits.py @ m30 (conflict resolution)
def allowed(upload, cfg):
    if upload.kind == 'pdf':
        return upload.size <= cfg.pdf_limit_kib
    return upload.size <= cfg.limit_kib * 1024
```

`POST /uploads` rejects the upload when `allowed` is false. An example deployed PDF configuration is `pdf_limit_kib = 512`.
