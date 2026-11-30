   
                                                   
                                             
   

from collections import defaultdict

from triad_classification import triad_class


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


                                                                        
                                         
                              
                                                   
                                                                        

def readCsvEdges(path):
    import csv
    with open(path, newline="", encoding="utf-8") as file:
        return [(int(r["sender"]), int(r["receiver"]))
                for r in csv.DictReader(file)]


def findFile(name):
    from pathlib import Path
    base = Path(__file__).resolve().parent
    for folder in (base, base / "results"):
        if (folder / name).exists():
            return folder / name
    raise FileNotFoundError(f"{name} not found - run main.py first")


if __name__ == "__main__":
    import csv
    from pathlib import Path

    R = 7099
    counts_a = countTriads(readCsvEdges(findFile(f"department_A_R{R}.csv")))
    counts_b = countTriads(readCsvEdges(findFile(f"department_B_R{R}.csv")))

    print("Class | Dept A | Dept B")
    for k in range(13):
        print(f"{k + 1:5d} | {counts_a[k]:6d} | {counts_b[k]:6d}")
    print(f"Total | {sum(counts_a):6d} | {sum(counts_b):6d}")

    out = Path(__file__).resolve().parent / f"counts_tables_R{R}.csv"
    with open(out, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Triad Class", "Dept A", "Dept B"])
        for k in range(13):
            writer.writerow([k + 1, counts_a[k], counts_b[k]])
    print("Saved:", out.name)
