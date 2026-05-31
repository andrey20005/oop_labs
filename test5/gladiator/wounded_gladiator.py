from gladiator.base_gladiator import BaseGladiator


class WoundedGladiator(BaseGladiator):
    def __init__(self):
        super().__init__()
        self.cuts: list[int] = []
    
    def add_cut(self, steps: int = 3):
        self.cuts.append(steps)
    
    def update(self):
        super().update()
        self.apply_physical_dmg(len(self.cuts))
        self.cuts = [step - 1 for step in self.cuts if step > 1]
