import random

chromosomes = ["010101", "110001", "000101", "101100"]

generations = 10
mutation_rate = 0.1

max_value = 2 ** len(chromosomes[0]) - 1


def mutate(child):
    child = list(child)

    for i in range(len(child)):
        if random.random() < mutation_rate:
            if child[i] == "0":
                child[i] = "1"
            else:
                child[i] = "0"

    return "".join(child)


for generation in range(generations):

    # Fitness calculation
    fitness = []

    for x in chromosomes:
        value = int(x, 2)
        fitness.append((value / max_value) * 100)

    # Selection
    parent1, parent2 = random.choices(
        chromosomes, weights=fitness, k=2
    )

    # Crossover
    point = random.randint(1, len(parent1) - 1)

    child1 = parent1[:point] + parent2[point:]
    child2 = parent2[:point] + parent1[point:]

    # Mutation
    child1 = mutate(child1)
    child2 = mutate(child2)

    # Remove 2 weakest chromosomes
    for i in range(2):
        index = fitness.index(min(fitness))

        chromosomes.pop(index)
        fitness.pop(index)

    # Add new children
    chromosomes.append(child1)
    chromosomes.append(child2)

    print("Generation:", generation + 1)
    print("Population:", chromosomes)


print("Best Chromosome:", max(chromosomes))
print("Best Decimal Value:", int(max(chromosomes), 2))