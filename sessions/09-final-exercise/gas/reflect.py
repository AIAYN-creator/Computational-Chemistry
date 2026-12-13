import math
lines = open('frz.xyz').read().split('\n')
n = int(lines[0])
at = []
for l in lines[2:2+n]:
    s = l.split()
    at.append([s[0], float(s[1]), float(s[2]), float(s[3])])

iso = [6,7,8,9,10,17,18,19,20,21,22,23,24]

def v(i, j):
    return [at[j-1][k] - at[i-1][k] for k in (1,2,3)]
def cross(a, b):
    return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]
def unit(a):
    m = math.sqrt(sum(x*x for x in a))
    return [x/m for x in a]

nr = unit(cross(v(4,3), v(4,1)))
ax = unit(v(4,11))
m = unit(cross(ax, nr))
P = at[3][1:]

for i in iso:
    r = at[i-1][1:]
    s = sum((r[k]-P[k])*m[k] for k in range(3))
    for k in range(3):
        at[i-1][k+1] = r[k] - 2*s*m[k]

def d(i, j):
    return math.sqrt(sum((at[i-1][k]-at[j-1][k])**2 for k in (1,2,3)))
for i, j in [(4,6), (10,11), (9,12), (9,1), (7,5), (7,3)]:
    print(i, j, round(d(i, j), 3))
fur = [i for i in range(1, n+1) if i not in iso]
otros = [d(i,j) for i in iso for j in fur if (i,j) not in [(6,4),(10,11)]]
print('contacto min (resto) =', round(min(otros), 3))

with open('geom_ts2.txt', 'w') as f:
    for a in at:
        f.write('%-2s %12.6f %12.6f %12.6f\n' % tuple(a))
