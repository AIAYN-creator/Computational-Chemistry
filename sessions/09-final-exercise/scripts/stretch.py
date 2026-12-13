import math
lines = open('prod_opt.xyz').read().split('\n')
n = int(lines[0])
at = []
for l in lines[2:2+n]:
    s = l.split()
    at.append([s[0], float(s[1]), float(s[2]), float(s[3])])

iso = [6,7,8,9,10,17,18,19,20,21,22,23,24]

def d(i, j):
    a, b = at[i-1], at[j-1]
    return math.sqrt(sum((a[k]-b[k])**2 for k in (1,2,3)))

v = [(at[5][k]-at[3][k]) + (at[9][k]-at[10][k]) for k in (1,2,3)]
norm = math.sqrt(sum(x*x for x in v))
u = [x/norm for x in v]

while (d(4,6) + d(10,11))/2 < 2.2:
    for i in iso:
        for k in (1,2,3):
            at[i-1][k] += 0.01*u[k-1]

print('4-6   =', round(d(4,6),3))
print('10-11 =', round(d(10,11),3))
fur = [i for i in range(1,n+1) if i not in iso]
otros = [d(i,j) for i in iso for j in fur if (i,j) not in [(6,4),(10,11)]]
print('contacto min (resto) =', round(min(otros),3))

with open('geom_ts.txt','w') as f:
    for a in at:
        f.write('%-2s %12.6f %12.6f %12.6f\n' % tuple(a))
