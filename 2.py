import random
import math

random.seed(42)

def fitness(angle):
    return 1000 * math.cos(math.radians(angle - 30))

n = 20
w, c1, c2 = 0.5, 1.5, 1.5

position = [random.uniform(0, 90) for _ in range(n)]
velocity = [random.uniform(-5, 5) for _ in range(n)]

pbest = position[:]
gbest = max(pbest, key=fitness)

for iteration in range(100):
    for i in range(n):
        r1, r2 = random.random(), random.random()

        velocity[i] = (
            w * velocity[i]
            + c1 * r1 * (pbest[i] - position[i])
            + c2 * r2 * (gbest - position[i])
        )

        position[i] += velocity[i]
        position[i] = max(0, min(90, position[i]))

        if fitness(position[i]) > fitness(pbest[i]):
            pbest[i] = position[i]

        if fitness(pbest[i]) > fitness(gbest):
            gbest = pbest[i]

print("Optimal tilt angle:", round(gbest, 2), "degrees")
print("Maximum irradiance:", round(fitness(gbest), 2), "W/m2")