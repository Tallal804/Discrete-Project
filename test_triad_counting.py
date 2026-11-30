                                 

import random
from itertools import combinations

from triad_classification import triad_class
from triad_counting import countTriads


def bruteForce(edges):
                                         
    edge_set = set(edges)
    nodes = sorted({x for edge in edge_set for x in edge})
    result = [0] * 13
    for a, b, c in combinations(nodes, 3):
        try:
            result[triad_class(a, b, c, edge_set) - 1] += 1
        except ValueError:                 
            pass
    return result


def testSimple():
                    
    r = countTriads([(1, 2), (2, 3)])
    assert len(r) == 13 and sum(r) == 1 and r[1] == 1
                         
    r = countTriads([(1, 2), (1, 3)])
    assert sum(r) == 1 and r[0] == 1
                           
    r = countTriads([(1, 3), (2, 3)])
    assert sum(r) == 1 and r[3] == 1
                     
    r = countTriads([(1, 2), (2, 3), (3, 1)])
    assert sum(r) == 1 and r[8] == 1
                          
    full = [(1, 2), (2, 1), (2, 3), (3, 2), (1, 3), (3, 1)]
    r = countTriads(full)
    assert sum(r) == 1 and r[12] == 1
    print("OK: simple shapes")


def testOnce():
                    
    assert sum(countTriads([(1, 2), (1, 3), (1, 4)])) == 3
                                            
    nodes = [1, 2, 3, 4]
    k4 = [(a, b) for a in nodes for b in nodes if a != b]
    r = countTriads(k4)
    assert sum(r) == 4 and r[12] == 4
    print("OK: every triad is counted exactly once")


def testEdgeCases():
    assert countTriads([]) == [0] * 13
    assert countTriads([(1, 2), (3, 4)]) == [0] * 13                     
    assert countTriads([(1, 2)]) == [0] * 13                            
    assert countTriads([(1, 1), (1, 2), (1, 3)]) == countTriads([(1, 2), (1, 3)])
    print("OK: empty graph, disconnected edges, self-loops")


def testInputOrder():
    edges = [(1, 2), (2, 3), (3, 1), (3, 4)]
    assert countTriads(edges) == countTriads(set(edges))
    assert countTriads(edges) == countTriads(list(reversed(edges)))
    print("OK: list/set and edge order give the same answer")


def testRandomGraphs():
    rng = random.Random(7099)
    for _ in range(300):
        n = rng.randint(3, 9)
        m = rng.randint(1, n * (n - 1))
        edges = set()
        for _ in range(m):
            u, v = rng.sample(range(n), 2)
            edges.add((u, v))
        fast = countTriads(edges)
        assert fast == bruteForce(edges), edges
    print("OK: 300 random graphs match the brute-force count")


if __name__ == "__main__":
    testSimple()
    testOnce()
    testEdgeCases()
    testInputOrder()
    testRandomGraphs()
    print()
    print("All tests passed!")
