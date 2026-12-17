"""make.fun: Minimum Vertex Cover, exact and fast.

Identity: |MVC| = n - |maximum independent set| = n - |maximum clique of complement|.
Clique search uses greedy colouring bound (Tomita-style) over Python ints used as bitsets.

Bitmask bound: every vertex set is held in a single Python int, so n must stay
below the interpreter's integer/shift comfort zone -- practically n <= 10**4 bits,
and the exponential search itself limits the real ceiling to roughly n <= 200.
"""

import os


def min_cover(n, adj):
    """Return the exact minimum vertex cover size of an undirected graph."""
    full = (1 << n) - 1
    # complement adjacency, excluding self loops
    adjc = [((full ^ adj[i]) & full) & ~(1 << i) for i in range(n)]
    best = 0

    def expand(size, P):
        nonlocal best
        if not P:
            if size > best:
                best = size
            return
        # greedy colouring of the candidate set gives an upper bound per vertex
        order = []
        colors = []
        U = P
        c = 0
        while U:
            c += 1
            Q = U
            while Q:
                low = Q & -Q
                v = low.bit_length() - 1
                Q ^= low
                Q &= ~adjc[v]
                U ^= low
                order.append(v)
                colors.append(c)
        # branch in reverse colour order so the bound prunes hardest first
        for i in range(len(order) - 1, -1, -1):
            if size + colors[i] <= best:
                return
            v = order[i]
            bit = 1 << v
            P ^= bit
            expand(size + 1, P & adjc[v])

    expand(0, full)
    return n - best


def main():
    inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outp = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outp, exist_ok=True)
    names = sorted(e for e in os.listdir(inp) if os.path.isfile(os.path.join(inp, e)))
    if not names:
        return
    fn = names[0]
    data = open(os.path.join(inp, fn)).read().split()
    if not data:
        return
    p = 0
    T = int(data[p]); p += 1
    out = []
    for _ in range(T):
        if p + 2 > len(data):
            break
        n = int(data[p]); m = int(data[p + 1]); p += 2
        adj = [0] * n
        for _ in range(m):
            u = int(data[p]); v = int(data[p + 1]); p += 2
            if u != v:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
        out.append(str(min_cover(n, adj)))
    target = os.path.join(outp, os.path.basename(fn)[:-3] + ".out")
    with open(target, "w") as fh:
        fh.write("\n".join(out) + "\n")


main()
