import random

def should_mutate(mutation_rate=0.1) -> bool:
	return random.random() <= mutation_rate

def mutate(gene: str) -> str:
	# change a bit
	if gene == '0':
		return '1'
	else:
		return '0'

def run_mutations(children: list, mutation_rate=0.1) -> list:
	mutated_children = []
	for child in children:
		new_child = ""
		for gene in child:
			if should_mutate(mutation_rate):
				new_child += mutate(gene)
			else:
				new_child += gene
		mutated_children.append(new_child)
	return mutated_children
