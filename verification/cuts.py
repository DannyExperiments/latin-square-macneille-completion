"""Dedekind--MacNeille lower cuts of the labelled 3D Bruhat Latin poset."""
import argparse
from contextlib import nullcontext
from gzip import GzipFile
from hashlib import sha256
from itertools import permutations, product


def latin_squares(n):
    rows = list(permutations(range(1, n + 1)))

    def extend(square):
        if len(square) == n:
            yield square
            return
        for row in rows:
            if all(a != b for old in square for a, b in zip(row, old)):
                yield from extend(square + (row,))

    return list(extend(()))


def corner_counts(square):
    n = len(square)
    return tuple(
        sum(value <= k for row in square[:i] for value in row[:j])
        for i, j, k in product(range(1, n + 1), repeat=3)
    )


def principal_ideals(squares):
    corners = list(map(corner_counts, squares))
    return [
        sum(1 << i for i, lower in enumerate(corners)
            if all(x >= y for x, y in zip(lower, upper)))
        for upper in corners
    ]


def all_cuts(ideals):
    cuts = {(1 << len(ideals)) - 1}
    for ideal in ideals:
        cuts.update({cut & ideal for cut in cuts})
    return cuts


def closure(mask, ideals):
    result = (1 << len(ideals)) - 1
    for ideal in ideals:
        if mask & ideal == mask:
            result &= ideal
    return result


def find_witness(ideals):
    # Favor principal cuts with few points. Output stable indices even for ties.
    small = sorted(range(len(ideals)), key=lambda i: (ideals[i].bit_count(), i))
    for j_pos, j in enumerate(small):
        for k in small[:j_pos]:
            y, z = ideals[j], ideals[k]
            join = closure(y | z, ideals)
            for i in small:
                x = ideals[i]
                if (x & join) == x and (x & y) == (x & z) and (x & y) != x:
                    return i, j, k
    raise ValueError('no witness of this particular form')


def mask_indices(mask):
    return [i for i in range(mask.bit_length()) if mask >> i & 1]


def analyze(n, output_path=None):
    squares = latin_squares(n)
    ideals = principal_ideals(squares)
    cuts = all_cuts(ideals)
    h = sha256()
    if output_path and output_path.endswith('.gz'):
        output = GzipFile(output_path, 'wb', mtime=0)
    elif output_path:
        output = open(output_path, 'wb')
    else:
        output = nullcontext(None)
    with output as f:
        for cut in sorted(cuts):
            line = f'{cut:x}\n'.encode('ascii')
            h.update(line)
            if f is not None:
                f.write(line)
    print(f'n={n}, squares={len(squares)}, pairs={sum(map(int.bit_count, ideals))}, '
          f'cuts={len(cuts)}, sha256={h.hexdigest()}')
    if n == 4:
        i, j, k = find_witness(ideals)
        x, y, z = (ideals[t] for t in (i, j, k))
        join = closure(y | z, ideals)
        lhs, rhs = x & join, closure((x & y) | (x & z), ideals)
        assert {x, y, z, x & y, x & z, join, lhs, rhs} <= cuts
        assert lhs != rhs
        print('witness principal square indices:', i, j, k)
        for t in (i, j, k):
            print(t, '/'.join(''.join(map(str, row)) for row in squares[t]),
                  'principal cut', mask_indices(ideals[t]))
        for label, mask in [('Y join Z', join), ('X meet Y', x & y),
                            ('X meet Z', x & z), ('lhs', lhs), ('rhs', rhs)]:
            print(label, mask_indices(mask))
        coords = list(product(range(1, n + 1), repeat=3))
        cx, cy, cz = (corner_counts(squares[t]) for t in (i, j, k))
        failures = [[pos for pos, a, b in zip(coords, cx, other) if a < b]
                    for other in (cy, cz)]
        print('corner inequalities C(X) < C(Y), C(X) < C(Z):', failures)
        assert all(a >= min(b, c) for a, b, c in zip(cx, cy, cz))
    return len(cuts), h.hexdigest()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('n', choices=[3, 4], type=int)
    parser.add_argument('--output', help='write canonical lower cuts in hex (gzip if ending in .gz)')
    args = parser.parse_args()
    analyze(args.n, args.output)
