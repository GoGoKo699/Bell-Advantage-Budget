"""Deterministic checks of the biased charge and the two-pair phase test."""
from math import sqrt
from itertools import product, permutations

def f(v):
    return 2 * sqrt(1 + v*v) - 2

def check():
    for i in range(101):
        s = i / 100
        for j in range(-100+i, 101-i):
            b = j / 100
            r = sum(sqrt(max(0, (1+t*b)**2 - s*s)) for t in (-1, 1)) / 2
            assert r*r + s*s <= 1 + 1e-13
    for strengths in product(range(16), repeat=4):
        x, y, z, t = (i/15 for i in strengths)
        mean = lambda u,v: (sqrt(1-u*u)+sqrt(1-v*v))/2
        assert x*y*z*t + mean(x,y)*mean(z,t) <= 1 + 1e-13

    # Verify the transformed signs directly for every common relabelling.
    weights = {0:9/16, 1:3/16, 2:3/16, 3:1/16}
    scores = []
    for perm in permutations(range(4)):
        probs = {}
        for phase, mass in weights.items():
            signs = [(-1)**((phase & perm[i]).bit_count()) for i in range(4)]
            assert signs[0]*signs[3] == signs[1]*signs[2]
            probs[signs[0]*signs[1], signs[0]*signs[2]] = mass
        score = f(sum(a*p for (a,b),p in probs.items()))
        for a in (-1,1):
            prob = sum(probs[a,b] for b in (-1,1))
            score += prob*f((probs[a,1]-probs[a,-1])/prob)
        scores.append(score)
    assert len(scores) == 24
    assert abs(max(scores)-2*f(.5)) < 1e-13
    assert abs(min(scores)-(f(.25)+5/8*f(.8))) < 1e-13
    print("Verified 24 relabellings, minimum and maximum bounds", min(scores), max(scores))

if __name__ == "__main__":
    check()
