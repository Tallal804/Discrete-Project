import random
from itertools import combinations

from triad_classification import triad_class
from triad_counting import countTriads


def bruteForce(edges):
    """Slow check: test every 3 nodes."""
    edge_set = set(edges)
    nodes = sorted({x for edge in edge_set for x in edge})
    result = [0] * 13
    for a, b, c in combinations(nodes, 3):
        try:
            result[triad_class(a, b, c, edge_set) - 1] += 1
        except ValueError:  # not connected
            pass
    return result