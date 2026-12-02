import sys
from itertools import pairwise

P = open(sys.argv[1]).read().strip()
K = "roygbv"

def distance(P):
    return sum(
        (K.index(b) - K.index(a)) % 6 or 6
        for a, b in pairwise("r" + P)
    )

print(distance(P))
print(distance("".join(sorted(P, key="rvbgyo".index))))