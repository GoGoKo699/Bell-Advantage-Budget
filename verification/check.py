"""Exhaustive answer-table checks for a biased-input CHSH example."""
from itertools import product
from math import log, log2, sqrt

bits = (0, 1)
pairs = list(product(bits, repeat=2))
q = [0.1, 0.2, 0.3, 0.4]
ra, rb = [0.13, 0.84], [0.98, 0.51]


def mass(z, p):
    return p if z else 1-p


def win(x, y, a, b):
    return int(a ^ b == x * y)


def tables():
    for a, b in product(pairs, repeat=2):
        weight = 1
        for i in bits:
            weight *= mass(a[i], ra[i]) * mass(b[i], rb[i])
        score = sum(t*win(x, y, a[x], b[y]) for t, (x, y) in zip(q, pairs))
        yield weight, score


def centered(x, y, a, b):
    return sum(mass(i, ra[x]) * mass(j, rb[y]) *
               (win(x,y,a,b)-win(x,y,i,b)-win(x,y,a,j)+win(x,y,i,j))
               for i,j in pairs)


w = list(tables())
omega = max(v for _,v in w)
mean = sum(p*v for p,v in w)
variance = sum(p*(v-mean)**2 for p,v in w)
energy = 0.0
for t, (x,y) in zip(q, pairs):
    for a in bits:
        assert abs(sum(mass(b,rb[y])*centered(x,y,a,b) for b in bits)) < 1e-12
    energy += t*t*sum(mass(a,ra[x])*mass(b,rb[y])*centered(x,y,a,b)**2
                      for a,b in pairs)
assert abs(omega - 0.9) < 1e-12
assert 0 < energy <= variance <= omega-mean
print("Interaction, variance, slack:", energy, variance, omega-mean)
for r in [1e-4, .02, .2, .5]:
    entropy = -r*log2(r)-(1-r)*log2(1-r)
    gain = (sqrt(1+4*r*(1-r))-1)/4
    assert 0 < gain <= 8*log(2)*entropy
    print("CHSH Schmidt weight, gain, ebits:", r,gain,entropy)
