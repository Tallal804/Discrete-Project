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

def testOnce():
    # star: 3 triads
    assert sum(countTriads([(1, 2), (1, 3), (1, 4)])) == 3
    # 4 nodes all mutual: 4 triads, Class 13
    nodes = [1, 2, 3, 4]
    k4 = [(a, b) for a in nodes for b in nodes if a != b]
    r = countTriads(k4)
    assert sum(r) == 4 and r[12] == 4
    print("OK: every triad is counted exactly once")

    if __name__ == "__main__":
    testSimple()
    testOnce()
    testEdgeCases()
    testInputOrder()
    testRandomGraphs()
    print()
    print("All tests passed!")