

import random
import os

ROLLS = [3023, 976, 8, 3092]

R = sum(ROLLS)

TOP_K = 20
RANDOM_NETWORKS = 20 + (R % 31)
SWAP_MULTIPLIER = 5 + (R % 6)
SEED = R

random.seed(SEED)

print("Group R:", R)
print("Top departments:", TOP_K)
print("Random networks:", RANDOM_NETWORKS)
print("Swap multiplier:", SWAP_MULTIPLIER)
print("Random seed:", SEED)

import gzip
import urllib.request

def fetchFile(url, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)

    if not os.path.exists(path):
        print("Downloading:", path)
        urllib.request.urlretrieve(url, path)

    return path


def loadEmails(path):
    edges = []

    if path.endswith(".gz"):
        file = gzip.open(path, "rt")
    else:
        file = open(path, "r")

    with file:
        for line in file:
            values = line.split()

            if len(values) >= 2:
                edges.append((int(values[0]), int(values[1])))

    return edges


def loadDepts(path):
    departments = {}

    if path.endswith(".gz"):
        file = gzip.open(path, "rt")
    else:
        file = open(path, "r")

    with file:
        for line in file:
            values = line.split()

            if len(values) >= 2:
                departments[int(values[0])] = int(values[1])

    return departments


def cleanEmails(edges):
    cleaned = set()

    for source, target in edges:
        if source != target:
            cleaned.add((source, target))

    return sorted(cleaned)

def getPair(ranked):
    pairs = []

    for i in range(20):
        for j in range(i + 1, 20):
            pairs.append((ranked[i][0], ranked[j][0]))

    pair_index = R % 190
    return pairs[pair_index]


def rankDepts(edges, departments):
    counts = {}

    for dept in departments.values():
        counts[dept] = 0

    for source, target in edges:
        if source in departments and target in departments:
            if departments[source] == departments[target]:
                dept = departments[source]
                counts[dept] += 1

    ranked = sorted(counts.items(), key=lambda x: (-x[1], x[0]))
    return ranked


def getSubgraph(edges, departments, selected_dept):
    nodes = {
        node for node, dept in departments.items()
        if dept == selected_dept
    }

    subgraph = [
        (source, target)
        for source, target in edges
        if source in nodes and target in nodes
    ]

    return nodes, subgraph   # Save department edges
def saveEdges(edges, path):
    with open(path, "w") as file:
        for source, target in edges:
            file.write(f"{source} {target}\n")


def saveNodes(nodes, path):
    with open(path, "w") as file:
        for node in sorted(nodes):
            file.write(f"{node}\n")

def saveParams(path, ranked, dept_a, dept_b):
    with open(path, "w") as file:
        file.write(f"Group R: {R}\n")
        file.write(f"Random networks: {RANDOM_NETWORKS}\n")
        file.write(f"Swap multiplier: {SWAP_MULTIPLIER}\n")
        file.write(f"Seed: {SEED}\n")
        file.write(f"Department A: {dept_a}\n")
        file.write(f"Department B: {dept_b}\n")