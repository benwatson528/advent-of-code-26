import itertools


def solve(barcodes) -> int:
    return sum(process_barcode(b)for b in barcodes)


def process_barcode(b):
    for i in range(len(b)):
        chunks = list(itertools.batched(b, i + 1))
        if set(chunks) == 1:
            return i + 1
        if all(process_chunks(chunks, j) for j in range(len(chunks[0]))):
            return i + 1
    return len(b)


def process_chunks(chunks, j):
    positional_chars = set()
    for chunk in chunks:
        if j < len(chunk):
            positional_chars.add(chunk[j])
    return len(positional_chars) == 1 or (len(positional_chars) == 2 and "?" in positional_chars)

