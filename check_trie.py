"""Exact verification of the variable-memory inequality. Standard library only."""
from collections import deque
from pathlib import Path


G = 3470971607


def check(ok):
    if not ok:
        raise ArithmeticError("invalid certificate")


def read_tree(bits, k):
    graph = {}

    def visit(word, m):
        check(m <= k)
        if next(bits) == "0":
            check(m >= 1)
            graph[(1 << m) | word] = []
            return
        visit(word, m + 1)
        visit((1 << m) | word, m + 1)

    visit(0, 0)
    check(next(bits, None) is None)
    return graph


def add_arcs(graph, c):
    k = len(c) - 1
    tail = [0] * (k + 3)
    for j in range(k, 1, -1):
        tail[j] = min(tail[j+1], c[j] + tail[j+2])
    for state in graph:
        m = state.bit_length() - 1
        word = state ^ (1 << m)
        first = m + 1 + (word >> (m - 1))
        cost_one = c[0] + c[1] + G*(word & 1) + tail[first] + sum(
            c[j] for j in range(2, m+1) if word >> (j-1) & 1)
        for x in range(2):
            extended = 2*word + x
            for n in range(1, m+2):
                out = (1 << n) | (extended & ((1 << n) - 1))
                if out in graph:
                    graph[state].append((out, cost_one if x else c[0]))
                    break
            else:
                raise ArithmeticError("unresolved transition")


def verify_potential(graph):
    h = dict.fromkeys(graph, 0)
    queue = deque(graph)
    active = set(queue)
    steps = 0
    while queue:
        steps += 1
        check(steps <= 1000 * len(graph))
        a = queue.popleft()
        active.remove(a)
        for b, w in graph[a]:
            if h[b] > h[a] + w:
                h[b] = h[a] + w
                if b not in active:
                    active.add(b)
                    queue.append(b)
    for a, arcs in graph.items():
        for b, w in arcs:
            check(w + h[a] - h[b] >= 0)


def verify():
    coeff, *rows = Path(__file__).with_name("suffix.txt").read_text(
        encoding="ascii").splitlines()
    c = list(map(int, coeff.split()))
    tree = bin(int("".join(rows), 16))[2:]
    graph = read_tree(iter(tree), len(c)-1)
    add_arcs(graph, c)
    verify_potential(graph)
    print("Verified", len(graph), "states and",
          sum(map(len, graph.values())), "arcs.")
    a, b, d = c[0], c[1], sum(c[2:])
    g = G + sum(max(0, -x) for x in c[2:])
    print("Necessary polynomial coefficients", a, b, d, g)
    q = 10**8
    for u, v, p, holes in [(0, 1, 32859372, False), (1, 20, 34296364, False),
                           (3, 4, 66309018, True)]:
        y = q - p if holes else p
        num = v*(a*q*q + b*y*q + d*y*y) + g*(v*y*y - (v-u)*p*p)
        check(num < 0)
        print(f"At {u}/{v} excluded density {p}/{q}")


if __name__ == "__main__":
    verify()
