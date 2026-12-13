import sys, math

def leer(fn):
    L = open(fn).read().split('\n')
    std, inp = None, None
    for i, l in enumerate(L):
        if 'Standard orientation' in l or 'Input orientation' in l:
            g = []; j = i + 5
            while '-----' not in L[j]:
                p = L[j].split(); g.append((int(p[1]), [float(p[3]), float(p[4]), float(p[5])])); j += 1
            if 'Standard' in l: std = g
            else: inp = g
    geo = std if std else inp
    modos = []
    i = 0
    while i < len(L):
        if L[i].strip().startswith('Frequencies --'):
            fr = [float(x) for x in L[i].split()[2:]]
            ir = [0.0] * len(fr)
            j = i
            while 'Atom  AN' not in L[j]:
                if 'IR Inten' in L[j]: ir = [float(x) for x in L[j].split()[3:]]
                j += 1
            vec = [[] for _ in fr]; j += 1
            while j < len(L) and len(L[j].split()) == 2 + 3 * len(fr):
                p = L[j].split()
                for k in range(len(fr)): vec[k].append([float(x) for x in p[2 + 3 * k: 5 + 3 * k]])
                j += 1
            for k in range(len(fr)): modos.append((fr[k], ir[k], vec[k]))
            i = j
        else:
            i += 1
    return geo, modos

def sub(a, b): return [a[0] - b[0], a[1] - b[1], a[2] - b[2]]
def dot(a, b): return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
def nrm(a): return math.sqrt(dot(a, a))

for fn in sys.argv[1:]:
    geo, modos = leer(fn)
    iN = [i for i, (z, r) in enumerate(geo) if z == 7][0]
    iO = sorted([i for i, (z, r) in enumerate(geo) if z == 8 and nrm(sub(r, geo[iN][1])) < 1.6],
                key=lambda i: nrm(sub(geo[i][1], geo[iN][1])))[:2]
    e = [sub(geo[o][1], geo[iN][1]) for o in iO]; e = [[x / nrm(v) for x in v] for v in e]
    print('')
    print('%s   N = %d, O = %d, %d   (N-O %.3f / %.3f A)' % (fn, iN + 1, iO[0] + 1, iO[1] + 1,
          nrm(sub(geo[iO[0]][1], geo[iN][1])), nrm(sub(geo[iO[1]][1], geo[iN][1]))))
    print('   nu      IR   %NO2     s      as   ->')
    for f, ir, v in modos:
        if f < 1000 or f > 1750: continue
        tot = sum(dot(u, u) for u in v)
        pno2 = 100.0 * (dot(v[iN], v[iN]) + dot(v[iO[0]], v[iO[0]]) + dot(v[iO[1]], v[iO[1]])) / tot
        s1 = dot(sub(v[iO[0]], v[iN]), e[0]); s2 = dot(sub(v[iO[1]], v[iN]), e[1])
        s, a = (s1 + s2) / math.sqrt(2), (s1 - s2) / math.sqrt(2)
        tag = ''
        if pno2 > 25 and abs(s) > 2 * abs(a): tag = 'nu_s(NO2)'
        elif pno2 > 25 and abs(a) > 2 * abs(s): tag = 'nu_as(NO2)'
        elif pno2 > 25: tag = 'NO2 mixed'
        print('%7.1f %6.0f %5.0f %7.3f %7.3f   %s' % (f, ir, pno2, s, a, tag))
