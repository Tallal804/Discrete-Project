                                      

import random
from randomization_stats import (randomize, checkDegrees, randomCounts,
                                 meanStd, zScore, getLabel, analyzeDept)


def makeGraph(n_nodes, n_edges, seed):
    rng = random.Random(seed)
    edges = set()
    while len(edges) < n_edges:
        u, v = rng.randrange(n_nodes), rng.randrange(n_nodes)
        if u != v:
            edges.add((u, v))
    return sorted(edges)


def testDegrees():
    for seed in range(20):
        g = makeGraph(30, 120, seed)
        checkDegrees(g, randomize(g, 10 * len(g), seed))
    print("OK: degrees are kept")


def testChanges():
    g = makeGraph(30, 120, 1)
    copy = list(g)
    new = randomize(g, 1000, 5)
    assert set(new) != set(g)
    assert g == copy
    print("OK: graph changes, input list is not modified")


def testSeed():
    g = makeGraph(30, 120, 2)
    assert randomize(g, 500, 7) == randomize(g, 500, 7)
    assert randomize(g, 500, 7) != randomize(g, 500, 8)
    assert randomize(g, 0, 7) == g
    print("OK: same seed gives same graph, 0 attempts changes nothing")


def testReject():
                                                
    g = [(u, v) for u in range(4) for v in range(4) if u != v]
    assert randomize(g, 1000, 1) == g
    print("OK: swaps are rejected when the new edge already exists")


def testStats():
    mean, sigma = meanStd([2, 4, 4, 4, 5, 5, 7, 9])
    assert mean == 5 and sigma == 2.0
    assert meanStd([3, 3, 3, 3]) == (3, 0.0)
    assert zScore(10, 5, 2) == 2.5
    assert zScore(10, 3, 0) == 0.0                                 
    assert getLabel(2.5) == "motif"
    assert getLabel(-2.5) == "anti-motif"
    assert getLabel(2.0) == "-" and getLabel(-2.0) == "-"
    print("OK: mean, population std, Z-score, labels")


def testPipeline():
                                        
    def fakeCount(edges):
        s = set(edges)
        return [sum(1 for u, v in s if (v, u) in s and u < v)] + [0] * 12

    edges = set()
    for i in range(0, 60, 2):
        edges |= {(i, i + 1), (i + 1, i)}                       
    edges = sorted(edges | set(makeGraph(60, 60, 9)))

    rows = analyzeDept(edges, fakeCount(edges), fakeCount, 25, 5 * len(edges), 123)
    assert len(rows) == 13
    assert rows[0]["label"] == "motif"
    assert rows[1]["z"] == 0.0
    print("OK: full pipeline finds the planted motif")


if __name__ == "__main__":
    testDegrees()
    testChanges()
    testSeed()
    testReject()
    testStats()
    testPipeline()
    print("\nAll tests passed!")
