"""Shared helpers for the tests."""
from itertools import product

from l1 import BODIES
from l1.language import Atom, Number, Universal, read_body


def body(name):
    return read_body(BODIES / f"{name}.txt")


def items_over(b, tokens=None, numbers=(1, 2, 3)):
    """A fixed list of items of forms R1 to R6 over the tokens of a body."""
    tokens = list(tokens if tokens is not None else b.member_tokens())
    out = []
    for x, k in product(tokens, repeat=2):
        out.append(Atom("belongs", "", (x, k)))
        if x < k:
            out.append(Atom("same", "", (x, k)))
    for word, n in b.relations:
        for args in product(tokens, repeat=n):
            out.append(Atom("occurs", word, args))
        for k in tokens:
            for others in product(tokens, repeat=n - 1):
                out.append(Universal("every", k, word, others))
                out.append(Universal("no", k, word, others))
    for k in tokens:
        for n in numbers:
            out.append(Number("least", n, k))
            out.append(Number("most", n, k))
    out += [a.denial() for a in out if isinstance(a, Atom)]
    return out
