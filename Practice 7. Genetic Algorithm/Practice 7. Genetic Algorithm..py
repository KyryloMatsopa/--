import random
import math


# -----------------------------
# Distance between two cities
# -----------------------------
def distance(city1, city2):
    x1, y1 = city1
    x2, y2 = city2
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


# -----------------------------
# Total route distance
# -----------------------------
def total_distance(route, cities):
    total = 0

    for i in range(len(route)):
        city_a = cities[route[i]]
        city_b = cities[route[(i + 1) % len(route)]]
        total += distance(city_a, city_b)

    return total


# -----------------------------
# Initial population
# -----------------------------
def generate_initial_population(num_routes, num_cities):
    population = []

    base = list(range(num_cities))

    for _ in range(num_routes):
        route = base[:]
        random.shuffle(route)
        population.append(route)

    return population


# -----------------------------
# Selection (tournament)
# -----------------------------
def selection(population, cities):
    selected = []

    for _ in range(len(population)):
        a = random.choice(population)
        b = random.choice(population)

        if total_distance(a, cities) < total_distance(b, cities):
            selected.append(a)
        else:
            selected.append(b)

    return selected


# -----------------------------
# Crossover (ordered crossover)
# -----------------------------
def crossover(parent1, parent2):
    size = len(parent1)

    start, end = sorted(random.sample(range(size), 2))

    child1 = [-1] * size
    child2 = [-1] * size

    child1[start:end] = parent1[start:end]
    child2[start:end] = parent2[start:end]

    def fill_child(child, parent):
        current = 0
        for gene in parent:
            if gene not in child:
                while child[current] != -1:
                    current += 1
                child[current] = gene
        return child

    child1 = fill_child(child1, parent2)
    child2 = fill_child(child2, parent1)

    return child1, child2


# -----------------------------
# Mutation (swap)
# -----------------------------
def mutation(route):
    r = route[:]

    i, j = random.sample(range(len(r)), 2)

    r[i], r[j] = r[j], r[i]

    return r


# -----------------------------
# MAIN SETUP
# -----------------------------
cities = [(0, 0), (2, 4), (5, 8), (9, 1), (3, 6)]

num_routes = 50
num_generations = 100
mutation_rate = 0.1

population = generate_initial_population(num_routes, len(cities))


# -----------------------------
# GENETIC LOOP
# -----------------------------
for generation in range(num_generations):

    selected = selection(population, cities)

    new_population = []

    for i in range(0, len(selected), 2):
        if i + 1 < len(selected):
            c1, c2 = crossover(selected[i], selected[i + 1])
            new_population.append(c1)
            new_population.append(c2)

    mutated = []

    for route in new_population:
        if random.random() < mutation_rate:
            mutated.append(mutation(route))
        else:
            mutated.append(route)

    population = mutated


# -----------------------------
# BEST RESULT
# -----------------------------
best_route = min(population, key=lambda r: total_distance(r, cities))

print("Best Route:", best_route)
print("Total Distance:", total_distance(best_route, cities))