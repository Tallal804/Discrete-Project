from itertools import permutations
from triad_classification import ARROWS, TABLE, getCode, triad_class


# code to edges
def makeEdges(code, nodes):
    edges = set()
    for bit in range(6):
        if (code // 2 ** bit) % 2 == 1:
            start, end = ARROWS[bit]
            edges.add((nodes[start], nodes[end]))
    return edges

def isLinked(edges, nodes):
    count = 0
    for left in range(3):
        for right in range(left + 1, 3):
            if (nodes[left], nodes[right]) in edges or (nodes[right], nodes[left]) in edges:
                count = count + 1
    return count >= 2

def testShapes():
    assert triad_class(1, 2, 3, {(1, 2), (1, 3)}) == 1 
    assert triad_class(1, 2, 3, {(1, 2), (2, 3)}) == 2  
    assert triad_class(1, 2, 3, {(1, 3), (2, 3)}) == 4  
    assert triad_class(1, 2, 3, {(1, 2), (2, 3), (3, 1)}) == 9 
    full = {(1, 2), (2, 1), (1, 3), (3, 1), (2, 3), (3, 2)}
    assert triad_class(1, 2, 3, full) == 13 
    print("OK: simple shapes")

def testCodes():
    for code in TABLE:
        edges = makeEdges(code, [0, 1, 2])
        assert triad_class(0, 1, 2, edges) == TABLE[code]
    print("OK: all 13 class codes give the right class")


def testOrder():
    edges = {(1, 2), (2, 3), (3, 1)}
    for first, second, third in permutations([1, 2, 3]):
        assert triad_class(first, second, third, edges) == 9
    print("OK: order of the nodes does not matter")


def testOthers():
    edges = {(1, 2), (2, 3), (3, 1), (3, 99), (99, 1), (7, 8)}
    assert triad_class(1, 2, 3, edges) == 9
    print("OK: edges outside the triad are ignored")


def testErrors():
    try:
        triad_class(1, 2, 3, {(1, 2)}) 
        assert False, "should have raised an error"
    except ValueError:
        pass
    try:
        triad_class(1, 1, 2, {(1, 2)})
        assert False, "should have raised an error"
    except ValueError:
        pass
    print("OK: bad input gives an error")
