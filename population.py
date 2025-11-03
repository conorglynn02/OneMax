import random

def make_population(total: int, length: int) -> list:
    pop = []
    for _ in range(total):
            current_individual = ''
            for _ in range(length):
                current_individual += str(random.randint(0, 1))
            pop.append(current_individual)

    return pop
