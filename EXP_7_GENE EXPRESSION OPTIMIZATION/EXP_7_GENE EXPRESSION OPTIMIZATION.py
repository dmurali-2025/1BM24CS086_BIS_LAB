import random

random.seed(42)

def fitness(genes):

    g1 = genes[0]
    g2 = genes[1]
    g3 = genes[2]

    production = 10 * g1 + 5 * g2 - 2 * g3
    stress = g1 ** 2 + g2 ** 2 + g3 ** 2
    cost = 2 * g1 + g2 + 3 * g3

    score = production - 0.5 * stress - 0.2 * cost

    return score


population_size = 20
num_genes = 3
mutation_rate = 0.1
crossover_rate = 0.8
generations = 100

lower_bound = 0
upper_bound = 5

population = []

for i in range(population_size):

    chromosome = []

    for j in range(num_genes):
        chromosome.append(
            random.uniform(lower_bound, upper_bound)
        )

    population.append(chromosome)


def gene_expression(chromosome):

    expressed_genes = []

    for gene in chromosome:
        expressed_genes.append(gene)

    return expressed_genes


def selection(population):

    parent1 = random.choice(population)
    parent2 = random.choice(population)

    if fitness(parent1) > fitness(parent2):
        return parent1[:]

    return parent2[:]


def crossover(parent1, parent2):

    child1 = parent1[:]
    child2 = parent2[:]

    if random.random() < crossover_rate:

        point = random.randint(1, num_genes - 1)

        child1 = parent1[:point] + parent2[point:]
        child2 = parent2[:point] + parent1[point:]

    return child1, child2


def mutation(chromosome):

    for i in range(num_genes):

        if random.random() < mutation_rate:

            chromosome[i] = random.uniform(
                lower_bound, upper_bound
            )

    return chromosome


best_solution = None
best_score = float('-inf')

for generation in range(generations):

    new_population = []

    for i in range(population_size // 2):

        parent1 = selection(population)
        parent2 = selection(population)

        child1, child2 = crossover(parent1, parent2)

        child1 = mutation(child1)
        child2 = mutation(child2)

        child1 = gene_expression(child1)
        child2 = gene_expression(child2)

        new_population.append(child1)
        new_population.append(child2)

    population = new_population

    for chromosome in population:

        score = fitness(chromosome)

        if score > best_score:

            best_score = score
            best_solution = chromosome[:]


print("Optimized Gene Expression Levels")

print("Gene 1:", round(best_solution[0], 4))
print("Gene 2:", round(best_solution[1], 4))
print("Gene 3:", round(best_solution[2], 4))

print("Maximum Fitness Score:", round(best_score, 4))

