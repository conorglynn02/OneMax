from config.config_reader import read_config
from population import make_population
from fitness import create_fitness_scores, average_fitness
from selection.roulette import RouletteSelection
from crossover import run_crossover
from mutation import run_mutations
from plot_results import plot_average_fitness_history

if __name__ == "__main__":
    config = read_config('config/config.json')
    pop = make_population(config.population_size, config.chromosome_length)
    fitness_scores = create_fitness_scores(pop)
    average_fitness_history = []

    for generation in range(1, config.max_generations + 1):
        current_average_fitness = average_fitness(pop)
        average_fitness_history.append(current_average_fitness)

        if current_average_fitness == config.chromosome_length:
            print("Optimal solution found!")
            break

        # selection
        selector = RouletteSelection()
        parents = selector.create_parents_pool(pop)
        # crossover
        children = run_crossover(parents, config.population_size, config.crossover_rate)
        # mutations
        mutated_children = run_mutations(children, config.mutation_rate)
        pop = mutated_children

print("The process is completed")
print("Elapsed generations: ", config.max_generations)
print(average_fitness_history)
plot_average_fitness_history(average_fitness_history)
