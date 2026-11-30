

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
