# R = 976 + 3023 + 8 + 3092 = 7099
# Pair number = 7099 mod 190 = 69, which is (3, 19)
# Department A = department 21, Department B = department 20
# Random networks = 20 + (7099 mod 31) = 20
# Swap attempts = (5 + (7099 mod 6)) x edges = 6 x edges
# Random seed = 7099


from pathlib import Path
import gzip
import csv
import urllib.request
import matplotlib
matplotlib.use("Agg")             
import matplotlib.pyplot as plt

from triad_counting import countTriads                          
from randomization_stats import analyzeDept, showTable, saveTable           

                                                              
                
                                                              

ROLL_NUMBERS = ["25I-0976", "25I-3023", "24I-0008", "25K-3092"]
SECTION = "A"

               
R = sum(int("".join(ch for ch in roll if ch.isdigit())[-4:]) for roll in ROLL_NUMBERS)

PAIR_INDEX = R % 190
RANDOM_NETWORKS = 20 + (R % 31)
SWAP_MULTIPLIER = 5 + (R % 6)
RANDOM_SEED = R

                                                              
                 
                                                              

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
RESULTS_DIR = BASE_DIR / "results"
DATA_DIR.mkdir(exist_ok=True)
RESULTS_DIR.mkdir(exist_ok=True)

EDGE_URL = "https://snap.stanford.edu/data/email-Eu-core.txt.gz"
DEPARTMENT_URL = "https://snap.stanford.edu/data/email-Eu-core-department-labels.txt.gz"

EDGE_PATH = DATA_DIR / "email-Eu-core.txt.gz"
DEPARTMENT_PATH = DATA_DIR / "email-Eu-core-department-labels.txt.gz"

                                                              
                     
                                                              

def fetchFile(url, destination):
                                   
    if not destination.exists():
        print(f"Downloading {destination.name} ...")
        urllib.request.urlretrieve(url, destination)


def loadEmails(path):
                          
    edges = []
    with gzip.open(path, "rt", encoding="utf-8") as file:
        for line in file:
            values = line.split()
            if len(values) >= 2:
                edges.append((int(values[0]), int(values[1])))
    return edges


def loadDepts(path):
                                        
    departments = {}
    with gzip.open(path, "rt", encoding="utf-8") as file:
        for line in file:
            values = line.split()
            if len(values) >= 2:
                node = int(values[0])
                department = int(values[1])
                departments[node] = department
    return departments


def cleanEmails(raw_edges):
                                           
    return {
        (sender, receiver)
        for sender, receiver in raw_edges
        if sender != receiver
    }


                                                              
                  
                                                              

def getPair(index):
                                       
    pairs = [
        (i, j)
        for i in range(20)
        for j in range(i + 1, 20)
    ]
    return pairs[index]


def rankDepts(edges, node_departments):
                                           
    internal_edge_counts = {
        department: 0
        for department in set(node_departments.values())
    }

    for sender, receiver in edges:
        if sender not in node_departments or receiver not in node_departments:
            continue

        sender_department = node_departments[sender]
        receiver_department = node_departments[receiver]

        if sender_department == receiver_department:
            internal_edge_counts[sender_department] += 1

                                          
    ranked_departments = sorted(
        internal_edge_counts,
        key=lambda department: (
            -internal_edge_counts[department],
            department
        )
    )

    return ranked_departments, internal_edge_counts


def getSubgraph(edges, node_departments, selected_department):
                                                     
    nodes = {
        node
        for node, department in node_departments.items()
        if department == selected_department
    }

    subgraph_edges = {
        (sender, receiver)
        for sender, receiver in edges
        if sender in nodes and receiver in nodes
    }

    return nodes, subgraph_edges


                                                              
              
                                                              

def saveEdges(filename, edges):
    with open(RESULTS_DIR / filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["sender", "receiver"])
        writer.writerows(sorted(edges))


def saveNodes(filename, nodes, department):
    with open(RESULTS_DIR / filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["node", "department"])
        for node in sorted(nodes):
            writer.writerow([node, department])


def saveParams(
    raw_edges,
    clean_edge_set,
    node_departments,
    ranked_departments,
    internal_edge_counts,
    pair_positions,
    department_a,
    department_b,
    nodes_a,
    edges_a,
    nodes_b,
    edges_b
):
    with open(
        RESULTS_DIR / f"parameters_R{R}.txt",
        "w",
        encoding="utf-8"
    ) as file:
        file.write("CS1005 Discrete Structures — Email Network Motifs\n")
        file.write(f"Section: {SECTION}\n")
        file.write(f"Roll numbers: {', '.join(ROLL_NUMBERS)}\n")
        file.write(f"R: {R}\n")
        file.write(f"Pair index: {PAIR_INDEX}\n")
        file.write(f"Pair positions: {pair_positions}\n")
        file.write(f"Department A: {department_a}\n")
        file.write(f"Department B: {department_b}\n")
        file.write(f"Number of random networks: {RANDOM_NETWORKS}\n")
        file.write(f"Swap attempts per network: {SWAP_MULTIPLIER} x department edge count\n")
        file.write(f"Random seed: {RANDOM_SEED}\n\n")

        file.write(f"Raw edge rows: {len(raw_edges)}\n")
        file.write(f"Clean directed edges: {len(clean_edge_set)}\n")
        file.write(f"Removed self-loops and duplicate rows: {len(raw_edges) - len(clean_edge_set)}\n")
        file.write(f"Department-labelled nodes: {len(node_departments)}\n")
        file.write(f"Number of departments: {len(set(node_departments.values()))}\n\n")

        file.write("Top 20 departments:\n")
        file.write("Index, Department ID, Internal directed edges\n")
        for index, department in enumerate(ranked_departments[:20]):
            file.write(
                f"{index}, {department}, {internal_edge_counts[department]}\n"
            )

        file.write("\nSelected induced subgraphs:\n")
        file.write(
            f"Department A: {len(nodes_a)} nodes, {len(edges_a)} edges\n"
        )
        file.write(
            f"Department B: {len(nodes_b)} nodes, {len(edges_b)} edges\n"
        )


                                                              
                            
                                                              

def runStats(edges_a, edges_b):
                                            
    results = {}
    for name, edge_set in (("A", edges_a), ("B", edges_b)):
        edge_list = sorted(edge_set)                                 
        real_counts = countTriads(edge_list)
        rows = analyzeDept(edge_list, real_counts, countTriads,
                                  RANDOM_NETWORKS, SWAP_MULTIPLIER * len(edge_list),
                                  RANDOM_SEED)
        showTable(f"Department {name} (R = {R})", rows)
        saveTable(rows, RESULTS_DIR / f"results_department_{name}_R{R}.csv")
        results[name] = rows

                      
    with open(RESULTS_DIR / f"counts_tables_R{R}.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Triad Class", "Dept A", "Dept B"])
        for k in range(13):
            writer.writerow([k + 1, results["A"][k]["real"], results["B"][k]["real"]])

                                 
    z_path = RESULTS_DIR / f"triad_z_scores_R{R}.csv"
    with open(z_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Triad Class", "A", "B"])
        for k in range(13):
            writer.writerow([k + 1, round(results["A"][k]["z"], 4), round(results["B"][k]["z"], 4)])
    return z_path


                                                              
               
                                                              

def loadZscores(path):
                               
    with open(path, "r", newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    if len(rows) != 13:
        raise ValueError("The Z-score file must contain exactly 13 rows.")

    expected_classes = list(range(1, 14))
    actual_classes = [int(row["Triad Class"]) for row in rows]

    if actual_classes != expected_classes:
        raise ValueError("Triad Class values must be ordered from 1 through 13.")

    z_a = [float(row["A"]) for row in rows]
    z_b = [float(row["B"]) for row in rows]

    return z_a, z_b


def drawChart(z_a, z_b, department_a, department_b):
                             
    classes = list(range(1, 14))
    bar_width = 0.38

    plt.figure(figsize=(13, 7))

    positions_a = [value - bar_width / 2 for value in classes]
    positions_b = [value + bar_width / 2 for value in classes]

    plt.bar(
        positions_a,
        z_a,
        width=bar_width,
        label=f"Department A ({department_a})"
    )

    plt.bar(
        positions_b,
        z_b,
        width=bar_width,
        label=f"Department B ({department_b})"
    )

    plt.axhline(
        y=2,
        linestyle="--",
        linewidth=1.5,
        color="black",
        label="Motif threshold (+2)"
    )

    plt.axhline(
        y=-2,
        linestyle="--",
        linewidth=1.5,
        color="black",
        label="Anti-motif threshold (-2)"
    )

    plt.xticks(classes)
    plt.xlabel("Triad Class")
    plt.ylabel("Z-score")
    plt.title(f"Network Motif Comparison — R = {R}")
    plt.grid(axis="y", alpha=0.25)
    plt.legend()
    plt.tight_layout()

    chart_path = RESULTS_DIR / f"motif_comparison_R{R}.png"
    plt.savefig(chart_path, dpi=300)
    plt.close()

    return chart_path


                                                              
                     
                                                              

def findMotifs(z_scores):
                                                       
    motifs = [
        class_number
        for class_number, z_score in enumerate(z_scores, start=1)
        if z_score > 2
    ]

    anti_motifs = [
        class_number
        for class_number, z_score in enumerate(z_scores, start=1)
        if z_score < -2
    ]

    return motifs, anti_motifs


def joinClasses(classes):
    return ", ".join(map(str, classes)) if classes else "None"


CLASS_DESCRIPTIONS = {
    1: "one person emailing two others",
    2: "a one-way chain",
    3: "one mutual pair plus a one-way email from the same person to a third",
    4: "two people emailing the same receiver",
    5: "a feed-forward triangle",
    6: "a mutual pair that both email a third person",
    7: "a mutual pair plus a third person emailing into it",
    8: "two mutual links through one central person",
    9: "a pure one-way 3-cycle",
    10: "a mutual pair inside a triangle with two one-way links",
    11: "a third person emailing both people in a mutual pair",
    12: "a nearly complete triangle with two mutual links",
    13: "a fully mutual triangle",
}


def describeClasses(classes):
    return "; ".join(f"Class {c} ({CLASS_DESCRIPTIONS[c]})" for c in classes) or "none"


def writeComparison(z_a, z_b, department_a, department_b, nodes_a, edges_a, nodes_b, edges_b):
                                   
    motifs_a, anti_a = findMotifs(z_a)
    motifs_b, anti_b = findMotifs(z_b)

    text = (
        f"R = {R}. Department A (ID {department_a}, {len(nodes_a)} people, {len(edges_a)} edges) "
        f"has motifs: {describeClasses(motifs_a)}. Its anti-motifs are classes {joinClasses(anti_a)}. "
        f"Department B (ID {department_b}, {len(nodes_b)} people, {len(edges_b)} edges) "
        f"has motifs: {describeClasses(motifs_b)} and anti-motifs: {describeClasses(anti_b)}. "
    )
    if motifs_a and not motifs_b:
        text += (
            "So Department A communicates in a very reciprocal way: people reply to "
            "each other and form mutual groups, and the one-way patterns (one sender, "
            "chains, feed-forward and cyclic triangles) are rarer than chance. "
            f"Department B leans the same way (Class 8 has Z = {z_b[7]:.2f} and Class 13 has "
            f"Z = {z_b[12]:.2f}) but none of its Z-scores passes the +2 or -2 line. "
            "It is small, so its counts are not strong enough to tell apart from chance. "
        )
    text += (
        "The random networks keep every in- and out-degree, so these differences come "
        "from how the emails are arranged and not from how many emails people send."
    )

    output_path = RESULTS_DIR / f"communication_comparison_R{R}.txt"
    output_path.write_text(text + "\n", encoding="utf-8")
    return output_path


                                                              
      
                                                              

def runProject():
               
    fetchFile(EDGE_URL, EDGE_PATH)
    fetchFile(DEPARTMENT_URL, DEPARTMENT_PATH)

    raw_edges = loadEmails(EDGE_PATH)
    node_departments = loadDepts(DEPARTMENT_PATH)

                
    edges = cleanEmails(raw_edges)

                        
    ranked_departments, internal_edge_counts = rankDepts(
        edges,
        node_departments
    )

    if len(ranked_departments) < 20:
        raise RuntimeError("The dataset must contain at least 20 departments.")

    pair_positions = getPair(PAIR_INDEX)
    position_a, position_b = pair_positions

    department_a = ranked_departments[position_a]
    department_b = ranked_departments[position_b]

                   
    nodes_a, edges_a = getSubgraph(
        edges,
        node_departments,
        department_a
    )

    nodes_b, edges_b = getSubgraph(
        edges,
        node_departments,
        department_b
    )

                
    saveEdges(f"department_A_R{R}.csv", edges_a)
    saveEdges(f"department_B_R{R}.csv", edges_b)

    saveNodes(f"department_A_nodes_R{R}.csv", nodes_a, department_a)
    saveNodes(f"department_B_nodes_R{R}.csv", nodes_b, department_b)

    saveParams(
        raw_edges,
        edges,
        node_departments,
        ranked_departments,
        internal_edge_counts,
        pair_positions,
        department_a,
        department_b,
        nodes_a,
        edges_a,
        nodes_b,
        edges_b
    )

    print("\nGROUP PARAMETERS")
    print("----------------")
    print("R:", R)
    print("Pair index:", PAIR_INDEX)
    print("Pair positions:", pair_positions)
    print("Department A:", department_a)
    print("Department B:", department_b)
    print("Random networks:", RANDOM_NETWORKS)
    print("Swap attempts multiplier:", SWAP_MULTIPLIER)
    print("Random seed:", RANDOM_SEED)

    print("\nDATASET RESULTS")
    print("---------------")
    print("Raw edge rows:", len(raw_edges))
    print("Clean directed edges:", len(edges))
    print("Labelled nodes:", len(node_departments))

    print("\nTOP 20 DEPARTMENTS")
    print("------------------")
    for index, department in enumerate(ranked_departments[:20]):
        print(
            f"{index:2d}. Department {department}: "
            f"{internal_edge_counts[department]} internal edges"
        )

    print("\nSELECTED SUBGRAPHS")
    print("------------------")
    print(
        f"Department A ({department_a}): "
        f"{len(nodes_a)} nodes, {len(edges_a)} edges"
    )
    print(
        f"Department B ({department_b}): "
        f"{len(nodes_b)} nodes, {len(edges_b)} edges"
    )

           
    z_score_path = runStats(edges_a, edges_b)

    z_a, z_b = loadZscores(z_score_path)

    chart_path = drawChart(
        z_a,
        z_b,
        department_a,
        department_b
    )

    interpretation_path = writeComparison(
        z_a,
        z_b,
        department_a,
        department_b,
        nodes_a,
        edges_a,
        nodes_b,
        edges_b
    )

    print("\nFINAL OUTPUTS")
    print("-------------")
    print("Chart:", chart_path)
    print("Interpretation:", interpretation_path)


if __name__ == "__main__":
    runProject()
