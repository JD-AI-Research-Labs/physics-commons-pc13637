"""Two exact potential tests for the exclusion upper bound. Standard library only."""

from collections import deque


BASE = (28, -146, 44, 38, 28, 21, 18, 12, 8, 7, 4, 2, 2, 1)
PRICE = 22_000_000
LONG = (
    12462933, -67466506, -2000000, -1741772, 8599095, 16139331,
    12215165, 14384276, 16841010, 11361991, 8521804, 9161316,
    5041455, -157350, 1894460, 3178987, -300601, -2000000,
    -245776, -439937, -1608951, -1755561, -1163886, -1337981,
    -1364423, -834721, -669949, -783083, -490976, -226016,
    -283258, -163524, 71341,
)


def check(test):
    if not test:
        raise ArithmeticError("certificate failure")


def cost(coeff, word):
    if word & 1 == 0:
        return coeff[0]
    return sum(coeff[:2]) + sum(c for j, c in enumerate(coeff[2:], 2)
                               if word >> j & 1)


def potentials(graph):
    # Shortest-path relaxation, followed by direct checks of every inequality.
    h = dict.fromkeys(graph, 0)
    queue = deque(graph)
    active = set(queue)
    steps = 0
    while queue:
        steps += 1
        check(steps <= 100 * len(graph))
        a = queue.popleft()
        active.remove(a)
        for b, value in graph[a]:
            y = h[a] + value
            if y < h[b]:
                h[b] = y
                if b not in active:
                    queue.append(b)
                    active.add(b)
    for a, arcs in graph.items():
        for b, value in arcs:
            check(value + h[a] - h[b] >= 0)
    return h


def extend(u):
    # The least significant bit is the newest. A one forbids the next one.
    yield 2*u
    if u & 1 == 0:
        yield 2*u + 1


def local_defects():
    states = [0]
    for _ in range(13):
        states = [w for u in states for w in extend(u)]
    graph = {u: [(w & 8191, cost(BASE, w)) for w in extend(u)] for u in states}
    h = potentials(graph)
    return {w: cost(BASE, w) + h[u] - h[w & 8191]
            for u in states for w in extend(u)}


def certify():
    defect = local_defects()
    k = len(LONG) - 1
    # Minimum tail cost on the unknown bits with adjacent ones forbidden.
    tail = [0] * (k + 3)
    for i in range(k, 13, -1):
        tail[i] = min(tail[i+1], LONG[i] + tail[i+2])

    # A leading sentinel one distinguishes equal suffixes at different lengths.
    words = sorted({w >> 1 for w in defect})
    graph = {}
    for m in range(13, k+1):
        more = []
        for u in words:
            arcs = []
            for w in extend(u):
                residual = defect[w & 16383]
                if residual:
                    out = (1 << 13) | (w & 8191)
                elif m == k:
                    out = (1 << k) | (w & ((1 << k)-1))
                else:
                    out = (1 << (m+1)) | w
                    more.append(w)
                first = m + 1 + (u >> (m-1))
                value = cost(LONG, w) + (w & 1)*tail[first] + PRICE*residual
                arcs.append((out, value))
            graph[(1 << m) | u] = arcs
        words = more
    potentials(graph)
    print(f"Verified {len(graph)} states and {sum(map(len, graph.values()))} arcs.")

    a, b, d = (PRICE*x + y for x, y in zip(
        (BASE[0], BASE[1], sum(BASE[2:])),
        (LONG[0], LONG[1], sum(LONG[2:])),
    ))
    print(f"Necessary polynomial coefficients {a}, {b}, {d}.")
    p, q = 328603, 10**6
    check(a*q*q + b*p*q + d*p*p < 0)
    print("Excluded density 328603/1000000.")


if __name__ == "__main__":
    certify()
