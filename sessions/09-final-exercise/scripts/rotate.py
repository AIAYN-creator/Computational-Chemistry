import math
at = []
for l in open('geom_ts2.txt'):
    s = l.split()
    if s:
        at.append([s[0], float(s[1]), float(s[2]), float(s[3])])
n = len(at)
iso = [6,7,8,9,10,17,18,19,20,21,22,23,24]
fur = [i for i in range(1, n+1) if i not in iso]

def d(i, j):
    return math.sqrt(sum((at[i-1][k]-at[j-1][k])**2 for k in (1,2,3)))
def unit(a):
    m = math.sqrt(sum(x*x for x in a))
    return [x/m for x in a]
def cmin():
    return min(d(i,j) for i in iso for j in fur if (i,j) not in [(6,4),(10,11)])

P = at[3][1:]
ax = unit([at[10][k+1]-P[k] for k in range(3)])
orig = {i: at[i-1][1:] for i in iso}

def rot(r, t):
    v = [r[k]-P[k] for k in range(3)]
    c, s = math.cos(t), math.sin(t)
    kxv = [ax[1]*v[2]-ax[2]*v[1], ax[2]*v[0]-ax[0]*v[2], ax[0]*v[1]-ax[1]*v[0]]
    kv = sum(ax[k]*v[k] for k in range(3))
    return [P[k] + v[k]*c + kxv[k]*s + ax[k]*kv*(1-c) for k in range(3)]
def apply(t):
    for i in iso:
        at[i-1][1:] = rot(orig[i], t)

apply(math.radians(5)); a = d(7,3)
apply(math.radians(-5)); b = d(7,3)
sgn = 1 if a > b else -1
apply(0)
deg = 0
while (min(d(9,1), d(7,3)) < 3.0 or cmin() < 2.2) and deg < 45:
    deg += 1
    apply(sgn*math.radians(deg))

print('giro =', sgn*deg, 'grados')
for i, j in [(4,6), (10,11), (9,12), (9,1), (7,5), (7,3)]:
    print(i, j, round(d(i, j), 3))
print('contacto min (resto) =', round(cmin(), 3))
with open('geom_ts2r.txt', 'w') as f:
    for a in at:
        f.write('%-2s %12.6f %12.6f %12.6f\n' % tuple(a))
