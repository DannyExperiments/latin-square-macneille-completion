from pathlib import Path
from gzip import decompress
from itertools import product
from hashlib import sha256

def squares(n):
    row, col, a = [0]*n, [0]*n, [0]*(n*n)
    def place(p):
        if p == n*n:
            yield tuple(a)
            return
        i,j = divmod(p,n)
        for s in range(n):
            b = 1 << s
            if (row[i]|col[j])&b:
                continue
            row[i] ^= b
            col[j] ^= b
            a[p] = s+1
            yield from place(p+1)
            row[i] ^= b
            col[j] ^= b
    return list(place(0))

def rank(a,n):
    return tuple(sum(a[r*n+c] <= k for r,c in product(range(i),range(j)))
                 for i,j,k in product(range(1,n),repeat=3))

def indices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask ^= bit

def run(n):
    board=squares(n)
    ranks=[rank(a,n) for a in board]
    full=(1<<len(board))-1
    upper=[0]*len(board)
    lower=[0]*len(board)
    for i,r in enumerate(ranks):
        for j,s in enumerate(ranks):
            if all(a>=b for a,b in zip(r,s)):
                upper[i]|=1<<j
                lower[j]|=1<<i
    essential=[]
    for j,upper_j in enumerate(upper):
        # The strict upper elements meet to j iff their common lower cone is down(j).
        meet=full
        for i in indices(upper_j ^ (1<<j)):
            meet &= lower[i]
        if meet != lower[j]:
            essential.append(j)
    if n == 4:
        w, x, y, z = [board.index(tuple(map(int, fields))) for fields in (
            "1234214334124321", "1234241331424321",
            "1234412334122341", "1234234134124123",
        )]
        assert set(indices(lower[x])) == {w, x}
        assert set(indices(lower[x] & lower[y])) == {w}
        assert set(indices(lower[x] & lower[z])) == {w}
        assert upper[y] & upper[z] & ~upper[x] == 0
    generators=[lower[j] for j in essential]
    attrs=(1<<len(generators))-1
    per_object=[]
    for i in range(len(board)):
        per_object.append(sum(1<<j for j,g in enumerate(generators) if (g>>i)&1))
    seen=set()
    def cbo(extent,intent,start):
        assert extent not in seen
        seen.add(extent)
        candidate=(attrs ^ intent) & ~((1<<start)-1)
        for j in indices(candidate):
            cut=extent & generators[j]
            cl=attrs
            for i in indices(cut):
                cl &= per_object[i]
            if (cl ^ intent) & ((1<<j)-1) == 0:
                cbo(cut,cl,j+1)
    init=attrs
    for a in per_object:
        init &= a
    cbo(full,init,0)
    lines=''.join(f'{m:x}\n' for m in sorted(seen)).encode()
    print(n,len(board),sum(x.bit_count() for x in lower),len(essential),len(seen),sha256(lines).hexdigest(),flush=True)
    return lines

run(3)
data=run(4)
path = Path(__file__).with_name('candidates') / 'latin-square-macneille-completion/object/order4.hex.gz'
assert data==decompress(path.read_bytes())
print('Canonical decompressed data match byte-for-byte.')
