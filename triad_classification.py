from itertools import permutations              

                    
ARROWS = [(0, 1), (0, 2), (1, 0), (1, 2), (2, 0), (2, 1)]

               
TABLE = {
    3: 1, 6: 2, 7: 3, 10: 4, 11: 5, 15: 6, 21: 7,
    23: 8, 25: 9, 27: 10, 30: 11, 31: 12, 63: 13,
}


           
def getCode(first, second, third, edges):
    nodes = [first, second, third]
    code = 0
    for bit in range(6):
        start, end = ARROWS[bit]
        if (nodes[start], nodes[end]) in edges:
            code = code + 2 ** bit             
    return code


            
def triad_class(a, b, c, edges):
    if a == b or a == c or b == c:
        raise ValueError("nodes must be different")

                   
    smallest = None
    for first, second, third in permutations([a, b, c]):
        code = getCode(first, second, third, edges)
        if smallest is None or code < smallest:
            smallest = code

                   
    if smallest not in TABLE:
        raise ValueError("nodes not connected")

    return TABLE[smallest]
