def fitness(individual: str) -> int:
	return individual.count("1")

def create_fitness_scores(pop) -> list:
    fitness_scores = [(individual, fitness(individual)) for individual in pop]
    return fitness_scores

def total_fitness(pop: list) -> int:
    total = 0
    for individual in pop:
        total += fitness(individual)
    return total

def average_fitness(pop: list) -> float:
    return total_fitness(pop) / len(pop)

def max_fitness(pop: list) -> int:
    max = 0
    for individual in pop:
        if fitness(individual) > max:
            max = fitness(individual)
    return max
