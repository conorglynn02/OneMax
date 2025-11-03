import random
from fitness import create_fitness_scores, total_fitness
from selection.selection_interface import ISelection

class RouletteSelection(ISelection):
	def _make_wheel(self, pop):
		fitness_scores = create_fitness_scores(pop)
		total = total_fitness(pop)

		if total == 0:
			# all fitnesses equal 0, so give equal weighting to all
			prob = 1 / len(fitness_scores)
			return [(individual, prob) for individual, _ in fitness_scores]

		wheel = [(individual, fitness/total) for individual, fitness in fitness_scores]

		return wheel

	def _select_one(self, wheel):
		pop = [individual for individual, _ in wheel]
		percents = [percent for _, percent in wheel]
		wheel_range = sum(percents)
		cumulative_probs= []

		next_val = 0		
		for percent in percents:
			new_next_val = next_val+percent
			cumulative_probs.append([next_val, new_next_val])
			next_val = new_next_val

		r = random.uniform(0, wheel_range)

		for  index, cumulative_prob  in enumerate(cumulative_probs):
			if r >= (cumulative_prob[0]) and r < (cumulative_prob[1]):
				return pop[index]
		# edge case
		return pop[-1]

	def create_parents_pool(self, pop: list) -> list:
		parents = []
		wheel = self._make_wheel(pop)
		for _ in pop:
			parent = self._select_one(wheel)
			parents.append(parent)
		return parents
