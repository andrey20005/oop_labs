from gladiator.base_gladiator import BaseGladiator


class BurningGladiator(BaseGladiator):
    def __init__(self) -> None:
        super().__init__()
        self._fire_strength = 0
    
    def apply_fire(self, fire: int):
        self._fire_strength = max(self._fire_strength, fire)
    
    def update(self):
        super().update()
        self.apply_dmg(self._fire_strength)
        self._fire_strength = max(self._fire_strength-1, 0)
