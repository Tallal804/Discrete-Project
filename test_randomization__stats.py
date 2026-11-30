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