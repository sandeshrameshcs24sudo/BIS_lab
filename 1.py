import random

random.seed(42)

weights = [2, 3, 4, 5, 9]
profits = [3, 4, 8, 8, 10]
capacity = 10
n = len(weights)

def fitness(chromosome):
    weight = sum(w * x for w, x in zip(weights, chromosome))
    profit = sum(p * x for p, x in zip(profits, chromosome))
    return profit if weight <= capacity else 0

population = [
    [random.randint(0, 1) for _ in range(n)]
    for _ in range(30)
]

for generation in range(100):
    population.sort(key=fitness, reverse=True)
    new_population = population[:2]

    while len(new_population) < 30:
        p1 = max(random.sample(population, 3), key=fitness)
        p2 = max(random.sample(population, 3), key=fitness)

        # Crossover
        if random.random() < 0.8:
            point = random.randint(1, n - 1)
            child = p1[:point] + p2[point:]
        else:
            child = p1[:]

        # Mutation
        for i in range(n):
            if random.random() < 0.1:
                child[i] = 1 - child[i]

        new_population.append(child)

    population = new_population

best = max(population, key=fitness)

print("Selected items:", best)
print("Total weight:", sum(w*x for w, x in zip(weights, best)))
print("Maximum profit:", fitness(best))