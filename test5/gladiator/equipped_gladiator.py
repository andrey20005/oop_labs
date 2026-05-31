from equipment.equipment import Equipment
from gladiator.attacking_gladiator import AttackingGladiator


class EquippedGladiator(AttackingGladiator):
    def __init__(self):
        super().__init__()
        self.equipments: list[Equipment] = []
