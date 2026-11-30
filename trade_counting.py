
def countTriads(edges):   
    
    edge_set = {(u, v) for u, v in edges if u != v}

    neighbors = defaultdict(set)
    for u, v in edge_set:
        neighbors[u].add(v)
        neighbors[v].add(u)

    counts = [0] * 13

    for v in neighbors:
        nbrs = sorted(neighbors[v])
        for i in range(len(nbrs)):
            for j in range(i + 1, len(nbrs)):
                u, w = nbrs[i], nbrs[j]

                closed = (u, w) in edge_set or (w, u) in edge_set
                if closed and v > min(u, w):
                    continue

                counts[triad_class(u, v, w, edge_set) - 1] += 1

    return counts
    

for a, b, c in combinations(nodes, 3):
        try:
            result[triad_class(a, b, c, edge_set) - 1] += 1
        except ValueError:  # not connected
            pass

        def testOnce():
    # star: 3 triads
    assert sum(countTriads([(1, 2), (1, 3), (1, 4)])) == 3
    # 4 nodes all mutual: 4 triads, Class 13
    nodes = [1, 2, 3, 4]
    k4 = [(a, b) for a in nodes for b in nodes if a != b]
    r = countTriads(k4)
    assert sum(r) == 4 and r[12] == 4
    print("OK: every triad is counted exactly once")

from pathlib import Path
import gzip
import csv
def saveEdges(filename, edges):
    with open(RESULTS_DIR / filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["sender", "receiver"])
        writer.writerows(sorted(edges))
        if __name__ == "__main__":
    runProject()
    if __name__ == "__main__":
    testSimple()
    testOnce()
    testEdgeCases()
    testInputOrder()
    testRandomGraphs()
    print()
    print("All tests passed!")