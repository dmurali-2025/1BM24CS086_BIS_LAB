import random
import math

def calculate_power(solution):

    temperature = solution[0]
    fuel_utilization = solution[1]
    air_utilization = solution[2]

    voltage = 0.8 - 0.0002 * (temperature - 800)
    voltage = voltage - 0.15 * fuel_utilization
    voltage = voltage - 0.05 * air_utilization

    current = 10 * fuel_utilization * air_utilization

    power = voltage * current

    return power


N = 20
Pa = 0.25
iterations = 100
alpha = 0.1

lower_bounds = [700, 0.4, 0.2]
upper_bounds = [1000, 0.9, 0.8]

beta = 1.5


def generate_nest():

    nest = []

    for i in range(3):
        value = random.uniform(lower_bounds[i], upper_bounds[i])
        nest.append(value)

    return nest


def levy_flight():

    u = random.gauss(0, 1)
    v = random.gauss(0, 1)

    step = u / (abs(v) ** (1 / beta) + 0.000001)

    return step


nests = []

for i in range(N):
    nests.append(generate_nest())


fitness = []

for nest in nests:
    fitness.append(calculate_power(nest))


best_index = fitness.index(max(fitness))
best_nest = nests[best_index][:]
best_power = fitness[best_index]


for iteration in range(iterations):

    for i in range(N):

        new_nest = []

        for j in range(3):

            step = levy_flight()

            new_value = nests[i][j] + alpha * step * (
                nests[i][j] - best_nest[j]
            )

            if new_value < lower_bounds[j]:
                new_value = lower_bounds[j]

            if new_value > upper_bounds[j]:
                new_value = upper_bounds[j]

            new_nest.append(new_value)

        new_power = calculate_power(new_nest)

        k = random.randint(0, N - 1)

        if new_power > fitness[k]:
            nests[k] = new_nest
            fitness[k] = new_power

    num_abandoned = int(Pa * N)

    sorted_indices = sorted(
        range(N),
        key=lambda x: fitness[x]
    )

    for i in range(num_abandoned):

        index = sorted_indices[i]

        nests[index] = generate_nest()
        fitness[index] = calculate_power(nests[index])

    current_best = fitness.index(max(fitness))

    if fitness[current_best] > best_power:
        best_power = fitness[current_best]
        best_nest = nests[current_best][:]


print("Optimal SOFC Operating Parameters")

print("Temperature:", round(best_nest[0], 2), "K")
print("Fuel Utilization:", round(best_nest[1], 4))
print("Air Utilization:", round(best_nest[2], 4))

print("Maximum Power Output:", round(best_power, 4))
