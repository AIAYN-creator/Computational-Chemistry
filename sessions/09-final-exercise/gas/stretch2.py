import math, sys
xyz, heavy = sys.argv[1], [int(x) for x in sys.argv[2].split()]
f1, d1, f2, d2 = map(int, sys.argv[3:7])
out = sys.argv[7]
lines = open(xyz).read().split('\n')
n = int(lines[0])
at = []
for l in lines[2:2+n]:
    s = l.split()
    at.append([s[0], float(s[1]), float(s[2]), float(s[3])])

def d(i, j):
    return math.sqrt(sum((at[i-1][k]-at[j-1][k])**2 for k in (1,2,3)))

pesados = [i for i in range(1, n+1) if at[i-1][0] != 'H']
iso = list(heavy)
for i in range(1, n+1):
    if at[i-1][0] == 'H':
        j = min(pesados, key=lambda h: d(i, h))
        if j in heavy:
            iso.append(i)
print('fragmento dieno:', sorted(iso), '->', len(iso), 'atomos')

v = [(at[d1-1][k]-at[f1-1][k]) + (at[d2-1][k]-at[f2-1][k]) for k in (1,2,3)]
norm = math.sqrt(sum(x*x for x in v))
u = [x/norm for x in v]
while (d(f1,d1) + d(f2,d2))/2 < 2.2:
    for i in iso:
        for k in (1,2,3):
            at[i-1][k] += 0.01*u[k-1]

print(f1, d1, round(d(f1,d1),3))
print(f2, d2, round(d(f2,d2),3))
fur = [i for i in range(1, n+1) if i not in iso]
otros = [d(i,j) for i in iso for j in fur if (j,i) not in [(f1,d1),(f2,d2)]]
print('contacto min (resto) =', round(min(otros),3))
with open(out, 'w') as f:
    for a in at:
        f.write('%-2s %12.6f %12.6f %12.6f\n' % tuple(a))
