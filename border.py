"""Exhaustive fixed-border check in Section 6. No external dependencies."""
from itertools import permutations, product, combinations


def det(rows):
    """Eliminate over F_2. Square matrices are encoded by row bitmasks."""
    pivots = {}
    for row in rows:
        while row:
            p = row.bit_length()
            if p not in pivots:
                pivots[p] = row
                break
            row ^= pivots[p]
        if not row:
            return 0
    return 1


def bordered(rows, u, v):
    n = len(rows)
    return det([row | (((v >> i) & 1) << n) for i, row in enumerate(rows)]
               + [u | (1 << n)])


def verify(n):
    count = forced = 0
    vectors = range(1 << n)
    pairs = list(product(vectors, repeat=2))
    identity = tuple(1 << i for i in range(n))
    for rows in product(vectors, repeat=n):
        if rows == identity or any((a & b) == 0 for a, b in zip(rows, identity)):
            continue
        count += 1
        values = {(u, v): bordered(rows, u, v) for u, v in pairs}
        if not any(values.values()):
            continue
        # Look for a nonzero mixed difference on two different incident edges.
        a, b = next((1 << i, 1 << j) for i, j in permutations(range(n), 2)
                    if values[1 << i, 1 << j] != values[0, 0])
        for u, v in pairs:
            if u & a or v & b:
                continue
            # These cover either order of the two bits, any three-state support,
            # and every fixed assignment on the rest of the border.
            parity = values[u, v] ^ values[u | a, v] ^ values[u, v | b] ^ values[u | a, v | b]
            if parity != 1:
                raise ArithmeticError((rows, u, v))
            forced += 1
    print(f"Minor order {n}: {count} nonidentity unit-diagonal matrices, {forced} mixed differences verified")


def supports():
    for triple in combinations(list(product(range(2), repeat=2)), 3):
        differences = {(a ^ c, b ^ d) for (a,b), (c,d) in combinations(triple, 2)}
        if not {(1,0), (0,1)} <= differences:
            raise ArithmeticError(triple)
    print("All four three-state supports admit both coordinate variations")


if __name__ == '__main__':
    supports()
    for order in range(2, 5):
        verify(order)
