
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