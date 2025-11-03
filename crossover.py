import random

def should_apply_crossover(crossover_rate=1.0) -> bool:
	return random.random() <= crossover_rate

# list of parents and choose two random ones to be crossed
def choose_parents(pop: list) -> tuple:
	mrParent = random.choice(pop)
	msParent = random.choice(pop)
	return mrParent, msParent

def crossover(mrParent: str, msParent: str) -> tuple:
	point = random.randint(1, len(mrParent) -1)

	awesomeSon = mrParent[:point] + msParent[point:]
	greatDaughter = msParent[:point] + mrParent[point:]

	return awesomeSon, greatDaughter

def run_crossover(parents: list, n: int, crossover_rate=1.0) -> list:
	children = []

	while len(children) < n:
		mrParent, msParent = choose_parents(parents)

		if should_apply_crossover(crossover_rate):
			awesomeSon, greatDaughter = crossover(mrParent, msParent)
		else:
			awesomeSon, greatDaughter = mrParent, msParent

		children.append(awesomeSon)
		if len(children) < n:
			children.append(greatDaughter)

	return children
