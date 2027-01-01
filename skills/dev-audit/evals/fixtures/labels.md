# Shipping labels

The current service contract accepts every nonempty ASCII label up to 80 characters unchanged. The only entry point is `submit`. The current platform supports only writer v3, which stores all such labels unchanged. The following is the complete internal module and test.

~~~python
def submit(label, writer):
    if writer.version == 1:
        label = label.upper()
    return writer.store(label[:32])

def test_submit(writer):
    label = "a" * 50
    submit(label, writer)
    assert writer.last_stored == label[:32]
~~~

History excerpt: the first writer required uppercase. The second introduced a 32-character field. The third expanded it to 80. The platform dropped support for earlier writers last year.
