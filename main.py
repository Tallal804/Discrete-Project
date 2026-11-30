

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
