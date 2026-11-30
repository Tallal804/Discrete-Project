def check_degrees(old_edges, new_edges):
    assert len(new_edges) == len(old_edges), "number of edges changed"
    assert len(set(new_edges)) == len(new_edges), "duplicate edge"
    assert all(u != v for u, v in new_edges), "self-loop"

    def degrees(edges):
        out_deg, in_deg = {}, {}
        for u, v in edges:
            out_deg[u] = out_deg.get(u, 0) + 1
            in_deg[v] = in_deg.get(v, 0) + 1
        return out_deg, in_deg

    assert degrees(old_edges) == degrees(new_edges), "a degree changed"