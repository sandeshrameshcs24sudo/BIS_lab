import random

rng = random.Random(17)
capacity = {"ICU": 20, "Ward": 80}
# Synthetic daily queue: bed type, priority (1 first), hours waited.
patients = [(kind, rng.randint(1, 3), rng.randint(1, 48))
            for kind, count in (("ICU", 25), ("Ward", 92))
            for _ in range(count)]
size = len(patients)

def allocate(keys):
    free = capacity.copy()
    admitted = []
    for i in sorted(range(size), key=lambda i: (patients[i][1], keys[i])):
        kind = patients[i][0]
        if free[kind]:
            admitted.append(i)
            free[kind] -= 1
    return admitted, sum(free.values())

def cost(keys):
    admitted, unused = allocate(keys)
    waiting = set(range(size)).difference(admitted)
    return sum(patients[i][2] for i in waiting) + 48 * unused

population = [[rng.random() for _ in patients] for _ in range(32)]
for generation in range(60):
    parents = sorted(population, key=cost)[:8]
    population = parents.copy()
    while len(population) < 32:
        a, b = rng.sample(parents, 2)
        cut = rng.randrange(1, size)
        child = a[:cut] + b[cut:]
        for i in range(size):
            if rng.random() < 0.04:
                child[i] = rng.random()
        population.append(child)

best = min(population, key=cost)
admitted, unused = allocate(best)
for kind in capacity:
    ids = [i + 1 for i in admitted if patients[i][0] == kind]
    print(kind, "beds allocated:", len(ids))
waiting = sorted(set(range(size)).difference(admitted))
print("Waiting patient IDs:", [i + 1 for i in waiting])
print("Hours already waited by this queue:", cost(best) - 48 * unused)
print("Unused beds:", unused)
