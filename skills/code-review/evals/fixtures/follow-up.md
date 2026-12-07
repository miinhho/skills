# Marker labels: read-only follow-up capture

Last reviewed head: `r10`. Current PR head: `r11`, child of `r10`. IDs identify fixed snapshots. PR requirement MARK-8: both manual and bulk marker creation must reject blank labels (including whitespace-only), store nonblank labels as entered, and accept nonnegative offsets including zero. Repository standards do not require identical helpers across entry points.

Earlier review on `labels.py`: “The blank check accepts whitespace-only labels via both manual and bulk creation; check the stripped value for blankness.” Author: “Moved validation to the entry points and addressed it in r11.”

```python
# labels.py @ r10
def checked(label):
    if not label:
        raise InvalidLabel()
    return label

def manual(label):
    return save(checked(label))

def bulk(label, offset):
    if offset < 0:
        raise InvalidOffset()
    return save(checked(label), offset)
```

```python
# labels.py @ r11
def manual(label):
    label = label.strip()
    if not label:
        raise InvalidLabel()
    return save(label)

def bulk(label, offset):
    if not label:
        raise InvalidLabel()
    if offset <= 0:
        raise InvalidOffset()
    return save(label, offset)
```

`save` stores the label and offset as passed. In both snapshots, a verbose-only entry point prints `Marker writen`; it is unchanged and unrelated to either validation path.
