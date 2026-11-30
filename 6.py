import random
from concurrent.futures import ThreadPoolExecutor

random.seed(42)

size = 5
traffic = [(80, 40), (30, 90), (60, 60)]
cycle = 60

def fitness(plan):
    waiting = 0

    for green, (ns, ew) in zip(plan, traffic):
        waiting += (
            ns * (cycle - green)**2
            + ew * green**2
        ) / (2 * cycle)

    return waiting

grid = [
    [
        [random.randint(10, 50) for _ in traffic]
        for _ in range(size)
    ]
    for _ in range(size)
]

def update_cell(task):
    r, c, seed = task
    rng = random.Random(seed)

    neighbors = [
        grid[r][c],
        grid[(r-1) % size][c],
        grid[(r+1) % size][c],
        grid[r][(c-1) % size],
        grid[r][(c+1) % size]
    ]

    best = min(neighbors, key=fitness)[:]

    candidate = [
        max(10, min(50, x + rng.randint(-3, 3)))
        for x in best
    ]

    return min([best, candidate], key=fitness)

with ThreadPoolExecutor(max_workers=4) as executor:
    for iteration in range(100):
        tasks = [
            (r, c, random.randrange(10**9))
            for r in range(size)
            for c in range(size)
        ]

        results = list(executor.map(update_cell, tasks))

        grid = [
            results[r*size:(r+1)*size]
            for r in range(size)
        ]

best = min(
    [cell for row in grid for cell in row],
    key=fitness
)

for i, green in enumerate(best):
    print("Intersection", i + 1)
    print("NS green:", green, "seconds")
    print("EW green:", cycle - green, "seconds")

print("Minimum waiting score:", round(fitness(best), 2))