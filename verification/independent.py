#!/usr/bin/env python3
"""Independent verifier. Run python3 panel/independent.py claim from the run root."""
import argparse
from functools import reduce
import gzip
import hashlib
import itertools
import json
from operator import and_
from pathlib import Path


def check(test, message):
    if not test:
        raise ValueError(message)


def latin_squares(n):
    # Place each symbol as a non-attacking permutation of column positions.
    candidates = []
    for p in itertools.permutations(range(n)):
        indices = tuple(i*n+j for i, j in enumerate(p))
        candidates.append((sum(1 << k for k in indices), indices))
    out, board = [], [0]*(n*n)

    def place(value, occupied):
        if value > n:
            out.append(tuple(board))
            return
        for mask, cells in candidates:
            if mask & occupied:
                continue
            for k in cells:
                board[k] = value
            place(value+1, occupied | mask)
    place(1, 0)
    return sorted(out)


def ranks(square, n):
    return tuple(sum(square[a*n+b] <= k for a in range(i) for b in range(j))
                 for i in range(1,n) for j in range(1,n) for k in range(1,n))


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask ^= bit


def intersection(indices, family, full):
    return reduce(and_, (family[i] for i in bits(indices)), full)


def coordinate_mask(rank, n):
    # Nested unary threshold bits turn dominance into subset testing.
    mask = 0
    for x in rank:
        mask = (mask << (n*n)) | ((1 << x)-1)
    return mask


def irreducibles(primal, dual, full):
    return [s for s, extent in enumerate(primal)
            if intersection(extent ^ (1 << s), dual, full) != dual[s]]


def canonical(masks):
    return ''.join(f'{m:x}\n' for m in sorted(masks)).encode('ascii')


def latin4_witness():
    return ['1234214334124321', '1234241331424321', '1234412334122341', '1234234134124123']


def finite(n, packet):
    squares = latin_squares(n)
    codes = [coordinate_mask(ranks(s,n),n) for s in squares]
    full = (1 << len(codes))-1
    lowers = [sum(1 << i for i,r in enumerate(codes) if r & c == c) for c in codes]
    uppers = [sum(1 << i for i,r in enumerate(codes) if r & c == r) for c in codes]
    joins, meets = irreducibles(lowers,uppers,full), irreducibles(uppers,lowers,full)
    # Generate upper cones of joins of irreducibles, then apply the lower derivation.
    upper_cuts = {full}
    for j in joins:
        upper_cuts.update([a & uppers[j] for a in upper_cuts])
    extent_lookup = [{b:intersection(b << k,lowers,full) for b in range(256) if (b << k) <= full}
                     for k in range(0,len(codes),8)]
    def derive(c):
        return reduce(and_, (t[b] for t,b in zip(extent_lookup,c.to_bytes(len(extent_lookup),'little'))),full)
    cuts = {derive(c) for c in upper_cuts}
    expected = {1:(1,1,1),2:(2,3,2),3:(12,52,35),4:(576,42729,45348)}[n]
    actual = len(squares), sum(x.bit_count() for x in lowers), len(cuts)
    check(actual == expected and len(cuts)==len(upper_cuts),f'n={n} counts {actual}')
    if n < 4:
        join_table = {(a,b):intersection(intersection(a|b,uppers,full),lowers,full) for a in cuts for b in cuts}
        check(all(a & join_table[b,c] == join_table[a&b,a&c] for a in cuts for b in cuts for c in cuts),'small distributivity')
    else:
        raw = gzip.decompress((packet/'object/order4.hex.gz').read_bytes())
        expected_bytes = canonical(cuts)
        def accept(raw):
            return raw == expected_bytes
        check(accept(raw),'canonical family differs')
        masks = sorted(cuts)
        lines = raw.splitlines(keepends=True)
        fake = next(i for i in itertools.count() if i not in cuts)
        for damage in (b''.join(lines[1:]),canonical(cuts|{fake}),canonical((cuts-{masks[0]})|{fake}),b''.join([lines[1],lines[0],*lines[2:]])):
            check(not accept(damage),'negative control accepted')
        context = json.loads((packet/'object/reduced-context.json').read_text())
        matrix = [sum(1 << i for i,j in enumerate(joins) if lowers[m] & (1 << j)) for m in meets]
        digest = hashlib.sha256(raw).hexdigest()
        check(len(joins)==len(meets)==129,'irreducible counts')
        check(context == dict(order=n, labelled_squares=len(squares), join_irreducibles=joins, meet_irreducibles=meets, column_masks=[f'{c:x}' for c in matrix], cuts=len(cuts),canonical_sha256=digest),'reduced context differs')
        # Each reduced column family represents its full cut via join signatures of squares.
        sq_sign = [sum(1 << i for i,j in enumerate(joins) if lo & (1 << j)) for lo in lowers]
        small = {(1 << len(joins))-1}
        for col in matrix:
            small.update([s & col for s in small])
        # Project each independently generated upper cut onto irreducibles; require all patterns.
        patterns = {sum(1<<i for i,j in enumerate(joins) if c & uppers[j] == c) for c in upper_cuts}
        check(small == patterns and len(small)==len(cuts),'reduced closure differs')
        check(all(sq_sign[s] == sum((1<<i) for i,j in enumerate(joins) if (uppers[s] & uppers[j])==uppers[s]) for s in range(len(squares))),'square signatures differ')
        wi,xi,yi,zi = [squares.index(tuple(map(int,s))) for s in latin4_witness()]
        coords = list(itertools.product(range(1,n),repeat=3))
        rx,ry,rz = [ranks(squares[i],n) for i in (xi,yi,zi)]
        check([q for q,a,b in zip(coords,rx,ry) if a<b] == [(2,2,1)],'order-four XY defect')
        check([q for q,a,b in zip(coords,rx,rz) if a<b] == [(2,2,3)],'order-four XZ defect')
        w,x,y,z = [lowers[i] for i in (wi,xi,yi,zi)]
        check(x == (1<<wi | 1<<xi) and (x&y)==(x&z)==w and x & derive(uppers[yi]&uppers[zi]) == x and w!=x,'order-four witness')
        check(int((packet/'object/00-cardinality.txt').read_text()) == len(cuts),'cardinality file')
        print('Order-four SHA-256',digest,'irreducibles',len(joins),len(meets))
    print('Order, squares, pairs, cuts:',n,*actual,flush=True)


WITNESSES = {
 5: ('12345/21453/45231/34512/53124','12345/31452/24531/45213/53124','12345/41253/35412/24531/53124',2,[(3,4,1)],[(1,0),(1,3)]),
 6: ('123456/245361/314625/436512/561234/652143','123456/234561/416325/345612/561234/652143','123456/416325/234561/345612/561234/652143',1,[(2,2,3),(2,3,3),(2,3,4)],[(5,9),(1,2)]),
 7: ('1234567/2413675/3142756/4567123/5376214/6725341/7651432','1234567/2143675/3412756/4567123/5376214/6725341/7651432','1234567/2413756/3142675/4567123/5376214/6725341/7651432',1,[(2,2,1),(2,2,2),(2,2,3)],[(1,1),(0,0)])}


def small_witness(n):
    x,y,z,w_index,defects,expected = WITNESSES[n]
    boards = [tuple(tuple(map(int,row)) for row in square.split('/')) for square in (x,y,z)]
    symbols = set(range(1,n+1))
    check(all(set(row)==symbols for b in boards for row in (*b,*zip(*b))),'Latin witness')
    coords = list(itertools.product(range(1,n+1),repeat=3))
    def number(board,i,j,k):
        return sum(v<=k for row in board[:i] for v in row[:j])
    rank = [{c:number(b,*c) for c in coords} for b in boards]
    rx,ry,rz = rank
    rw = rank[w_index]
    check(all(rx[c]>=min(ry[c],rz[c]) for c in coords),'pointwise min')
    check([c for c in coords if rx[c]<rw[c]]==defects,'defect set')
    first = tuple(range(1,n+1))
    results = []
    for rv in (ry,rz):
        count = [0,0]
        # Construct row permutations column-by-column; test the current column cutoff immediately.
        def fill(prefix,row,remaining):
            i,j = len(prefix)+1,len(row)+1
            for v in sorted(remaining):
                if any(old[j-1] == v for old in prefix):
                    continue
                new = row+(v,)
                board = prefix+(new,)
                if any(number(board,i,j,k)<max(rx[i,j,k],rv[i,j,k]) for k in symbols):
                    continue
                if j < n:
                    fill(prefix,new,remaining-{v})
                else:
                    count[i-2]+=1
                    if i==2:
                        fill(board,(),symbols)
                    else:
                        check(all(number(board,*c)>=rw[c] for c in defects),'actual deficient prefix')
        fill((first,),(),symbols)
        results.append(tuple(count))
    check(results==expected,f'n={n} prefix counts {results}')
    print('Order, deficiencies, prefix counts:',n,defects,results,flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('claim',type=Path)
    root=p.parse_args().claim
    for size in range(5,8):
        small_witness(size)
    for size in range(1,5):
        finite(size,root)
