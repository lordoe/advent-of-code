import sys
from collections import deque

# red (r), orange (o), yellow (y), green (g), blue (b), and violet (v)

K = {
    'r': 'o',
    'o': 'y',
    'y': 'g',
    'g': 'b',
    'b': 'v',
    'v': 'r'
}

Rev = {
    'o': 'r',
    'y': 'o',
    'g': 'y',
    'b': 'g',
    'v': 'b',
    'r': 'v'
}

def findnext(P: deque, p):
    while not p in P:
        p = Rev[p]
    P.remove(p)
    return p

P = deque(open(sys.argv[1]).read().split()[0])
C = 0

c = 0
k = 'r'
p = P.popleft()
while True:
    k = K[k]
    c+=1
    if k == p:
        C+=c
        c=0
        if not P:
            break
        # p = P.popleft() # -> part 1
        p = findnext(P, p)
    
print(C)