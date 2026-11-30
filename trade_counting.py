
import csv
from collections import defaultdict
from pathlib import Path

from triad_classification import triad_class

R = 7099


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