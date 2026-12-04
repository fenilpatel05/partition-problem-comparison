import json
import random
import time

#I did use AI to assist in writing the code because my brain was fried dealing with my neighbors
#I've proofread and edited it, and wrote the json implementation for it as well
random.seed()
datasets = []
with open("../../tests/test_inputs/test_cases.json", "r", encoding="utf-8") as file:
    data = json.load(file)
    for key, value in data.items():
        if key == "conditions":
            for item in value:
                datasets.append(item)

max_gen = 500

def fitness(chromosome: List[int], numbers: List[int]):
    sum_a = sum(num for bit, num in zip(chromosome, numbers) if bit == 0)
    sum_b = sum(num for bit, num in zip(chromosome, numbers) if bit == 1)
    return abs(sum_a - sum_b)

def mutate(chromosome: List[int], mutation_rate: float):
    return [1 - bit if random.random() < mutation_rate else bit for bit in chromosome]

def tournament_selection(population: List[List[int]], fitnesses: List[int], k: int = 3):
    selected_indices = random.sample(range(len(population)), k)
    best_idx = min(selected_indices, key=lambda idx: fitnesses[idx])
    return population[best_idx][:]

def uniform_crossover(parent1: List[int], parent2: List[int], crossover_rate: float):
    if random.random() > crossover_rate:
        return parent1[:], parent2[:]

    child1, child2 = [], []
    for g1, g2 in zip(parent1, parent2):
        if random.random() < 0.5:
            child1.append(g1)
            child2.append(g2)
        else:
            child1.append(g2)
            child2.append(g1)
    return child1, child2

def genetic_partition(
        numbers: List[int],
        pop_size: int,
        generations: int = max_gen,
        crossover_rate: float = 0.5,
        mutation_rate: float = None,
        elitism_count: int = 2
):

    n = len(numbers)
    if mutation_rate is None:
        mutation_rate = 1.0 / n  # Standard heuristic: ~1 bit flip per chromosome

    # 1. Initialize random binary population
    population = [[random.randint(0, 1) for _ in range(n)] for _ in range(pop_size)]

    best_chromosome = None
    best_diff = float('inf')

    for gen in range(generations):
        # 2. Evaluate fitness
        fitnesses = [fitness(ind, numbers) for ind in population]

        # Track best solution found
        for ind, diff in zip(population, fitnesses):
            if diff < best_diff:
                best_diff = diff
                best_chromosome = ind[:]

        # Early exit if an exact partition is found
        if best_diff == 0 or (best_diff == 1 and sum(numbers) % 2 == 1):
            break

        # 3. Elitism: carry over top solutions unchanged
        sorted_pop = [x for _, x in sorted(zip(fitnesses, population), key=lambda pair: pair[0])]
        next_population = sorted_pop[:elitism_count]

        # 4. Selection, Crossover, and Mutation
        while len(next_population) < pop_size:
            p1 = tournament_selection(population, fitnesses)
            p2 = tournament_selection(population, fitnesses)
            c1, c2 = uniform_crossover(p1, p2, crossover_rate)
            next_population.append(mutate(c1, mutation_rate))
            if len(next_population) < pop_size:
                next_population.append(mutate(c2, mutation_rate))

        population = next_population

    subset_a = [num for bit, num in zip(best_chromosome, numbers) if bit == 0]
    subset_b = [num for bit, num in zip(best_chromosome, numbers) if bit == 1]
    return subset_a, subset_b, best_diff, (gen+1)



if __name__ == "__main__":
    for dataset in datasets:
        for item in dataset["cases"]:
            start = time.perf_counter()
            group1, group2, difference, generations = genetic_partition(item["numbers"], dataset["element_count"])
            end = time.perf_counter()
            execution_time = (end - start) * 1000
            print("Group 1:", group1)
            print("Group 2:", group2)
            print("Group 1 sum:", sum(group1))
            print("Group 2 sum:", sum(group2))
            print("Difference:", difference)
            print("Generations:", generations)
            print("Execution time:", execution_time, "milliseconds\n")




