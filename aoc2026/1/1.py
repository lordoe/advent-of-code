import sys

F = [int(i) for i in open(sys.argv[1]).read().split()]
S = set(F)
C = [F.count(i) for i in S]
Z = list(zip(C,S))
Z.sort()
# reversed = part1
# Z.reverse()

S = Z[:3]
P = [i[1] for i in S]

p=1
for i in P:
    p*=i

print(p)
