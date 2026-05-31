from dice import DiceRoll


class BaseGladiator:
    def __init__(self):
        self._hp: int = 8
        self._dexterity: int = 8
        self._strength: int = 8
    
    @property
    def hp(self) -> int:
        return self._hp
    
    @property
    def dexterity(self) -> int:
        return self._dexterity
    
    @property
    def strength(self) -> int:
        return self._strength

    def apply_dmg(self, dmg: int):
        self._hp = max(0, self._hp - dmg)
    
    def check_hit(self, hit_roll: DiceRoll) -> bool:
        return hit_roll.roll() >= 10

    def apply_physical_dmg(self, dmg: DiceRoll):
        self.apply_dmg(dmg.roll())
    
    def update(self):
        pass 

def stat_to_modiff(stat: int) -> int:
    return (stat - 10) // 2
