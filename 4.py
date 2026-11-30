import random
import math

random.seed(42)

def cost(x):
    return 0.05 * (x - 60)**2 + 500

def levy_flight():
    beta = 1.5

    sigma = (
        math.gamma(1 + beta)
        * math.sin(math.pi * beta / 2)
        / (math.gamma((1 + beta) / 2)
           * beta * 2**((beta - 1) / 2))
    )**(1 / beta)

    u = random.gauss(0, sigma)
    v = random.gauss(0, 1)

    return u / max(abs(v), 1e-10)**(1 / beta)

n = 25
pa = 0.25

nests = [random.uniform(0, 100) for _ in range(n)]
best = min(nests, key=cost)

for iteration in range(100):
    for i in range(n):
        new = nests[i] + levy_flight()
        new = max(0, min(100, new))

        j = random.randrange(n)

        if cost(new) < cost(nests[j]):
            nests[j] = new

    nests.sort(key=cost)

    # Abandon the worst nests
    for i in range(n - int(pa * n), n):
        nests[i] = random.uniform(0, 100)

    current_best = min(nests, key=cost)

    if cost(current_best) < cost(best):
        best = current_best

print("Optimal production:", round(best), "units")
print("Minimum cost:", round(cost(best), 2))