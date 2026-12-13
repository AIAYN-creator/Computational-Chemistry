import sys, math
L = open(sys.argv[1]).read().split('\n')
geos = []; rev = None
for i, l in enumerate(L):
    if 'REVERSE' in l and rev is None and geos: rev = len(geos)
    if 'Input orientation' in l or 'Standard orientation' in l:
        g = []; j = i + 5
        while '-----' not in L[j]:
            p = L[j].split(); g.append([float(p[3]), float(p[4]), float(p[5])]); j += 1
        geos.append(g)
def d(g, a, b): return math.sqrt(sum((g[a-1][k] - g[b-1][k]) ** 2 for k in range(3)))
P = [(4, 6), (10, 11), (14, 7), (13, 7), (11, 12), (12, 14)]
def show(tag, g): print('%-22s' % tag + '  '.join('%5.2f' % d(g, a, b) for a, b in P))
print('%-22s' % 'A' + '  '.join('%5s' % ('%d-%d' % ab) for ab in P))
print('geometries: %d, REVERSE at: %s' % (len(geos), rev))
show('TS (first)', geos[0])
if rev: show('branch 1 (end)', geos[rev - 1])
show('branch 2 (end)', geos[-1])
