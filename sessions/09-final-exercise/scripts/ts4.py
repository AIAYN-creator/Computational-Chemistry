#!/usr/bin/env python3
# ts4.py: TS-II endo-anillo a partir de la geometría congelada de ts3
# Uso: python3 ts4.py frz3.xyz ts3-frz_gas.com ts4-frz_gas.com
import sys, math
xyz, plantilla, salida = sys.argv[1], sys.argv[2], sys.argv[3]
L = open(xyz).read().split('\n')
n = int(L[0])
sym = [l.split()[0] for l in L[2:2 + n]]
c = [list(map(float, l.split()[1:4])) for l in L[2:2 + n]]
sub = lambda a, b: [a[k] - b[k] for k in range(3)]
add = lambda a, b: [a[k] + b[k] for k in range(3)]
mul = lambda a, s: [a[k] * s for k in range(3)]
dot = lambda a, b: sum(a[k] * b[k] for k in range(3))
cross = lambda a, b: [a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0]]
unit = lambda a: mul(a, 1.0 / math.sqrt(dot(a, a)))
d = lambda g, i, j: math.sqrt(dot(sub(g[i-1], g[j-1]), sub(g[i-1], g[j-1])))
pesados = [i for i in range(1, n + 1) if sym[i-1] != 'H']
iso = [6, 7, 8, 9, 10]
for i in range(1, n + 1):
    if sym[i-1] == 'H':
        cerca = min(pesados, key=lambda j: d(c, i, j))
        if cerca in (6, 7, 8, 9, 10):
            iso.append(i)
nf = [i for i in range(1, n + 1) if i not in iso]
print('isopreno:', iso)
C4 = c[3]
u = unit(sub(c[10], C4))
nrm = unit(cross(sub(c[2], C4), sub(c[0], C4)))
m = unit(cross(u, nrm))
g = [p[:] for p in c]
for i in iso:
    p = g[i-1]
    g[i-1] = sub(p, mul(m, 2 * dot(sub(p, C4), m)))
def gira(geo, ang):
    t = math.radians(ang)
    out = [p[:] for p in geo]
    for i in iso:
        v = sub(geo[i-1], C4)
        r = add(add(mul(v, math.cos(t)), mul(cross(u, v), math.sin(t))),
                mul(u, dot(u, v) * (1 - math.cos(t))))
        out[i-1] = add(C4, r)
    return out
def contacto_min(geo):
    best = 99.0
    for i in iso:
        for j in nf:
            if (i, j) in ((6, 4), (10, 11)):
                continue
            best = min(best, d(geo, i, j))
    return best
signo = 1 if d(gira(g, 1), 7, 3) > d(g, 7, 3) else -1
for ang in range(0, 91):
    h = gira(g, signo * ang)
    if min(d(h, 8, 1), d(h, 7, 3)) >= 3.0 and contacto_min(h) >= 2.2:
        break
if not (min(d(h, 8, 1), d(h, 7, 3)) >= 3.0 and contacto_min(h) >= 2.2): print('AVISO: choques, NO lanzar')
print('giro: %d grados' % (signo * ang))
for i, j in [(4, 6), (10, 11), (8, 1), (7, 3), (8, 12), (7, 5)]:
    print(i, j, round(d(h, i, j), 3))
print('contacto mínimo:', round(contacto_min(h), 3))
T = open(plantilla).read().replace('ts3', 'ts4').split('\n')
k = next(i for i, l in enumerate(T) if l.strip() == '0 1')
geo = ['%-2s %12.6f %12.6f %12.6f' % (sym[i], h[i][0], h[i][1], h[i][2]) for i in range(n)]
open(salida, 'w').write('\n'.join(T[:k + 1] + geo + T[k + 1 + n:]))
print('escrito', salida)
