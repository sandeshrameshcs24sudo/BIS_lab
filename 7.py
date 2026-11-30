import random

random.seed(42)

subjects = ["Maths", "DBMS", "OS", "CN", "AI", "SE"]

conflicts = [
    (0, 1), (0, 2), (1, 2),
    (1, 3), (2, 4), (3, 4),
    (4, 5), (0, 5)
]

n = len(subjects)
slots = 3

# Gene expression: genotype to timetable
def express(genes):
    order = sorted(range(n), key=lambda i: genes[i])
    timetable = [-1] * n

    for subject in order:
        def penalty(slot):
            count = 0

            for a, b in conflicts:
                if a == subject and timetable[b] == slot:
                    count += 1
                elif b == subject and timetable[a] == slot:
                    count += 1

            return count

        timetable[subject] = min(range(slots), key=penalty)

    return timetable

def fitness(genes):
    timetable = express(genes)

    return sum(
        timetable[a] == timetable[b]
        for a, b in conflicts
    )

population = [
    [random.random() for _ in range(n)]
    for _ in range(30)
]

for generation in range(100):
    population.sort(key=fitness)

    if fitness(population[0]) == 0:
        break

    new_population = population[:2]

    while len(new_population) < 30:
        p1 = min(random.sample(population, 3), key=fitness)
        p2 = min(random.sample(population, 3), key=fitness)

        # Crossover
        if random.random() < 0.8:
            point = random.randint(1, n - 1)
            child = p1[:point] + p2[point:]
        else:
            child = p1[:]

        # Mutation
        for i in range(n):
            if random.random() < 0.1:
                child[i] = random.random()

        new_population.append(child)

    population = new_population

best = min(population, key=fitness)
timetable = express(best)

print("Optimized Examination Timetable")

for slot in range(slots):
    print("Slot", slot + 1, ":",
          [subjects[i] for i in range(n)
           if timetable[i] == slot])

print("Total conflicts:", fitness(best))