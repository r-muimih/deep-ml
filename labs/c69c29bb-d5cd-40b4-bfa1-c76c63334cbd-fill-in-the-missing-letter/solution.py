import math
from collections import defaultdict

L = "abcdefghijklmnopqrstuvwxyz"
ALPHA = L + "$"          # 26 letters + end-of-name symbol
IDX = {c: i for i, c in enumerate(ALPHA)}
ORDER = 4                # n-gram order (context of 3 letters)


class WB:
    """Witten-Bell interpolated character n-gram."""
    def __init__(self, seqs, n):
        self.n = n
        self.cnt = [defaultdict(lambda: defaultdict(int)) for _ in range(n)]
        for s in seqs:
            t = "^" * (n - 1) + s + "$"
            for i in range(n - 1, len(t)):
                for k in range(n):
                    self.cnt[k][t[i - k:i]][t[i]] += 1
        self.tot = [{h: sum(d.values()) for h, d in c.items()} for c in self.cnt]
        self.typ = [{h: len(d) for h, d in c.items()} for c in self.cnt]
        self.cache = {}

    def dist(self, h):
        r = self.cache.get(h)
        if r is not None:
            return r
        p = [1.0 / 27] * 27
        for k in range(self.n):
            ctx = h[len(h) - k:] if k else ""
            d = self.cnt[k].get(ctx)
            if d is None:
                break
            T, N = self.typ[k][ctx], self.tot[k][ctx]
            z = N + T
            p = [(d.get(c, 0) + T * p[j]) / z for j, c in enumerate(ALPHA)]
        self.cache[h] = p
        return p


def seq_scores(m, pre, post):
    """Log-prob contribution of each candidate letter in the gap."""
    n = m.n
    t0 = "^" * (n - 1) + pre
    g = len(t0)
    tail = post + "$"
    out = []
    for c in L:
        t = t0 + c + tail
        lp = 0.0
        for i in range(g, min(len(t), g + n)):   # only positions that see the gap
            lp += math.log(m.dist(t[i - n + 1:i])[IDX[t[i]]])
        out.append(lp)
    return out


def train(names):
    names = [s for s in names if s]
    fwd = WB(names, ORDER)
    bwd = WB([s[::-1] for s in names], ORDER)
    return (fwd, bwd)


def predict(model, masked):
    fwd, bwd = model
    i = masked.index("_")
    pre, post = masked[:i], masked[i + 1:]
    sf = seq_scores(fwd, pre, post)
    sb = seq_scores(bwd, post[::-1], pre[::-1])
    s = [0.5 * (a + b) for a, b in zip(sf, sb)]
    mx = max(s)
    p = [math.exp(v - mx) for v in s]
    z = sum(p)
    return [x / z * 0.999 + 0.001 / 26 for x in p]   # floor: never rule a letter out
