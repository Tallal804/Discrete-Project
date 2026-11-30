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

def randomize(edges, attempts, seed):
    rng = random.Random(seed)
    edge_list = list(edges)       
    edge_set = set(edge_list)     
    m = len(edge_list)
    if m < 2:
        return edge_list

    for _ in range(attempts):
        i = rng.randrange(m)
        j = rng.randrange(m)
        a, b = edge_list[i]
        c, d = edge_list[j]
        
        if i == j or a == d or c == b:
            continue
        if (a, d) in edge_set or (c, b) in edge_set:
            continue
        
        edge_set -= {(a, b), (c, d)}
        edge_set |= {(a, d), (c, b)}
        edge_list[i] = (a, d)
        edge_list[j] = (c, b)

    return edge_list

def null_model_counts(edges, count_fn, num_networks, attempts, seed):
    master = random.Random(seed)
    all_counts = []
    for _ in range(num_networks):
        random_edges = randomize(edges, attempts, master.randrange(2 ** 32))
        check_degrees(edges, random_edges)
        all_counts.append(count_fn(random_edges))
    return all_counts


def mean_and_pstd(values):
    n = len(values)
    mean = sum(values) / n
    variance = sum((x - mean) ** 2 for x in values) / n
    return mean, math.sqrt(variance)


def z_score(real, mean, sigma):
    if sigma == 0:
        return 0.0
    return (real - mean) / sigma


def label_for(z):
    if z > 2:
        return "motif"
    if z < -2:
        return "anti-motif"
    return "-"

def analyze_department(edges, real_counts, count_fn, num_networks, attempts, seed):
    random_counts = null_model_counts(edges, count_fn, num_networks, attempts, seed)
    rows = []
    for k in range(13):
        mean, sigma = mean_and_pstd([counts[k] for counts in random_counts])
        z = z_score(real_counts[k], mean, sigma)
        rows.append({"class": k + 1, "real": real_counts[k], "mean": mean,
                     "std": sigma, "z": z, "label": label_for(z)})
    return rows

def print_table(title, rows):
    print(title)
    print("Class     Real       Mean       Std        Z  Result")
    for r in rows:
        print(f"{r['class']:5d} {r['real']:8d} {r['mean']:10.2f} {r['std']:9.2f} "
              f"{r['z']:8.2f}  {r['label']}")
    print()


def save_table_csv(rows, path):
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Class", "Real count", "Random mean", "Random std", "Z-score", "Result"])
        for r in rows:
            writer.writerow([r["class"], r["real"], round(r["mean"], 4),
                             round(r["std"], 4), round(r["z"], 4), r["label"]])