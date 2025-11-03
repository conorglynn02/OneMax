from selection.selection_interface import ISelection

class TournamentSelection(ISelection):
    def create_parents_pool(self, pop):
        raise NotImplementedError("Tournament selection is not yet implemented.")
