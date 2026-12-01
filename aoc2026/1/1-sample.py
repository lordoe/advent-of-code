import sys
from collections import Counter
from math import prod

F = map(int, open(sys.argv[1]).read().split())
C = Counter(F)

print(prod(i for i, _ in C.most_common(3)))       # Part 1
print(prod(i for i, _ in C.most_common()[-3:]))   # Part 2
