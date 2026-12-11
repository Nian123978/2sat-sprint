import os
import sys


def solve(data):
    nums = list(map(int, data.split()))
    t = nums[0]
    p = 1
    out = []
    for _ in range(t):
        n = nums[p]
        m = nums[p + 1]
        p += 2
        N2 = 2 * n
        nm1 = N2 - 1
        # Implication graph, lazy adjacency: g[u] is None when u has no
        # outgoing edge (a trivial singleton SCC, never contradictory).
        # Literal l maps to node l + n - 1 (l > 0) or l + n (l < 0);
        # its negation is node nm1 - node.
        g = [None] * N2
        roots = []
        for _ in range(m):
            a = nums[p]
            b = nums[p + 1]
            p += 2
            if a == -b:
                continue
            ia = a + n - (a > 0)
            ib = b + n - (b > 0)
            na = nm1 - ia
            nb = nm1 - ib
            lst = g[na]
            if lst is None:
                g[na] = [ib]
                roots.append(na)
            else:
                lst.append(ib)
            lst = g[nb]
            if lst is None:
                g[nb] = [ia]
                roots.append(nb)
            else:
                lst.append(ia)
        # Iterative Tarjan SCC, only from roots (nodes with outgoing edges).
        # A component is contradictory iff it holds some literal and its
        # negation; return UNSAT the moment one completes.
        idx = [-1] * N2
        low = [0] * N2
        onstk = bytearray(N2)
        comp = [-1] * N2
        stack = []
        cnt = 0
        cid = 0
        sat = True
        for s in roots:
            if idx[s] >= 0:
                continue
            idx[s] = low[s] = cnt
            cnt += 1
            stack.append(s)
            onstk[s] = 1
            call = [(s, iter(g[s]))]
            while call:
                v, it = call[-1]
                adv = False
                for w in it:
                    iw = idx[w]
                    if iw < 0:
                        gw = g[w]
                        if gw is None:
                            idx[w] = low[w] = cnt
                            cnt += 1
                            comp[w] = cid
                            cid += 1
                        else:
                            idx[w] = low[w] = cnt
                            cnt += 1
                            stack.append(w)
                            onstk[w] = 1
                            call.append((w, iter(gw)))
                            adv = True
                            break
                    elif onstk[w] and iw < low[v]:
                        low[v] = iw
                if not adv:
                    call.pop()
                    if call:
                        par = call[-1][0]
                        if low[v] < low[par]:
                            low[par] = low[v]
                    if low[v] == idx[v]:
                        while True:
                            w = stack.pop()
                            onstk[w] = 0
                            comp[w] = cid
                            if comp[nm1 - w] == cid:
                                sat = False
                                break
                            if w == v:
                                break
                        cid += 1
                        if not sat:
                            break
            if not sat:
                break
        out.append(b'SAT' if sat else b'UNSAT')
    return b'\n'.join(out) + b'\n'


def main():
    cid = None
    path = None
    try:
        for nm in os.listdir('/input'):
            if nm.endswith('.in'):
                path = '/input/' + nm
                cid = nm[:-3]
                break
    except OSError:
        pass
    if path is None:
        # Local/sample mode: read stdin, print the answer.
        try:
            data = sys.stdin.buffer.read()
        except OSError:
            return
        if data:
            sys.stdout.buffer.write(solve(data))
        return
    with open(path, 'rb') as f:
        data = f.read()
    outpath = '/output/' + cid + '.out'
    try:
        os.makedirs('/output', exist_ok=True)
        os.chmod('/output', 0o755)
    except OSError:
        pass
    with open(outpath, 'wb') as f:
        f.write(solve(data))
    try:
        # The grader reads outputs as another user: never leave them
        # readable only by owner/group, whatever the sandbox umask is.
        os.chmod(outpath, 0o644)
    except OSError:
        pass


if __name__ == '__main__':
    main()
