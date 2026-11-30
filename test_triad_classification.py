from itertools import permutations
from triad_classification import ARROWS, TABLE, getCode, triad_class


# code to edges
def makeEdges(code, nodes):
    edges = set()
    for bit in range(6):
        if (code // 2 ** bit) % 2 == 1:
            start, end = ARROWS[bit]
            edges.add((nodes[start], nodes[end]))
    return edges
