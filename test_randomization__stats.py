import random
from randomization_stats import (randomize, check_degrees, null_model_counts,
                                 mean_and_pstd, z_score, label_for, analyze_department)


def make_graph(n_nodes, n_edges, seed):
    rng = random.Random(seed)
    edges = set()
    while len(edges) < n_edges:
        u, v = rng.randrange(n_nodes), rng.randrange(n_nodes)
        if u != v:
            edges.add((u, v))
    return sorted(edges)


def test_degrees_kept():
    for seed in range(20):
        g = make_graph(30, 120, seed)
        check_degrees(g, randomize(g, 10 * len(g), seed))
    print("OK: degrees are kept")


def test_graph_changes_and_input_unchanged():
    g = make_graph(30, 120, 1)
    copy = list(g)
    new = randomize(g, 1000, 5)
    assert set(new) != set(g)
    assert g == copy
    print("OK: graph changes, input list is not modified")


def test_seed():
    g = make_graph(30, 120, 2)
    assert randomize(g, 500, 7) == randomize(g, 500, 7)
    assert randomize(g, 500, 7) != randomize(g, 500, 8)
    assert randomize(g, 0, 7) == g
    print("OK: same seed gives same graph, 0 attempts changes nothing")



def test_rejection():
    # every possible edge exists, so every swap must be rejected
    g = [(u, v) for u in range(4) for v in range(4) if u != v]
    assert randomize(g, 1000, 1) == g
    print("OK: swaps are rejected when the new edge already exists")


def test_stats():
    mean, sigma = mean_and_pstd([2, 4, 4, 4, 5, 5, 7, 9])
    assert mean == 5 and sigma == 2.0
    assert mean_and_pstd([3, 3, 3, 3]) == (3, 0.0)
    assert z_score(10, 5, 2) == 2.5
    assert z_score(10, 3, 0) == 0.0          # sigma = 0 gives Z = 0
    assert label_for(2.5) == "motif"
    assert label_for(-2.5) == "anti-motif"
    assert label_for(2.0) == "-" and label_for(-2.0) == "-"
    print("OK: mean, population std, Z-score, labels")


def test_pipeline():
    def fake_count(edges):
        s = set(edges)
        return [sum(1 for u, v in s if (v, u) in s and u < v)] + [0] * 12

    edges = set()
    for i in range(0, 60, 2):
        edges |= {(i, i + 1), (i + 1, i)}     
    edges = sorted(edges | set(make_graph(60, 60, 9)))

    rows = analyze_department(edges, fake_count(edges), fake_count, 25, 5 * len(edges), 123)
    assert len(rows) == 13
    assert rows[0]["label"] == "motif"
    assert rows[1]["z"] == 0.0
    print("OK: full pipeline finds the planted motif")