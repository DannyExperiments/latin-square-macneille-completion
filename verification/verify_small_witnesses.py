"""Verify nondistributivity at orders 5,6,7 using only the Python standard library."""
from itertools import permutations, product

# Entries are X, Y, Z and the index (0-based among the three) of W.
examples = {
    5: (
        '12345/21453/45231/34512/53124',
        '12345/31452/24531/45213/53124',
        '12345/41253/35412/24531/53124', 2),
    6: (
        '123456/245361/314625/436512/561234/652143',
        '123456/234561/416325/345612/561234/652143',
        '123456/416325/234561/345612/561234/652143', 1),
    7: (
        '1234567/2413675/3142756/4567123/5376214/6725341/7651432',
        '1234567/2143675/3412756/4567123/5376214/6725341/7651432',
        '1234567/2413756/3142675/4567123/5376214/6725341/7651432', 1),
}


def rank(square, i, j, k):
    return sum(v <= k for row in square[:i] for v in row[:j])


def verify(n, example):
    latin = [tuple(tuple(map(int, r)) for r in s.split('/')) for s in example[:3]]
    symbols = list(range(1,n+1))
    for square in latin:
        assert len(square) == n
        assert all(sorted(r) == symbols for r in square)
        assert all(sorted(c) == symbols for c in zip(*square))
        assert list(square[0]) == symbols
    x, y, z = latin
    w = latin[example[3]]
    coords = list(product(range(1, n), repeat=3))
    assert all(rank(x,*t) >= min(rank(y,*t),rank(z,*t)) for t in coords)
    bad = [t for t in coords if rank(x,*t) < rank(w,*t)]
    assert bad and max(i for i,j,k in bad) <= 3

    # A rectangle can only be below X if its first permutation is the identity.
    # Subtract that common row from all comparisons for subsequent row prefixes.
    pairs = list(product(range(1, n), repeat=2))
    perms = list(permutations(symbols))
    candidates = [p for p in perms if all(a != b for a,b in zip(p,symbols))]
    row_rank = {p: tuple(sum(v <= k for v in p[:j]) for j,k in pairs)
                for p in candidates}
    missing = [(i, pairs.index((j,k)),rank(w,i,j,k)-rank(w,1,j,k)) for i,j,k in bad]
    checks = []
    for other in (y,z):
        minima = {
            i: [max(rank(x,i,j,k),rank(other,i,j,k)) - rank(x,1,j,k) for j,k in pairs]
            for i in (2,3)}
        n2 = n3 = 0
        for p, a in row_rank.items():
            if any(v < need for v,need in zip(a,minima[2])):
                continue
            n2 += 1
            for q,b in row_rank.items():
                if any(c == d for c,d in zip(p,q)):
                    continue
                if any(v+u < need for v,u,need in zip(a,b,minima[3])):
                    continue
                n3 += 1
                for i,t,need in missing:
                    assert a[t]+(b[t] if i==3 else 0) >= need
        checks.append((n2,n3))
    print(f'n={n}   W={"XYZ"[example[3]]}   deficient coordinates={bad}')
    print(f'  number of admissible (second rows, three-row prefixes): XY={checks[0]}, XZ={checks[1]}')


if __name__ == '__main__':
    for n, example in examples.items():
        verify(n, example)
