from attack.attack_with_miss import AttackWithMiss
from dice import DiceRoll
from gladiator.base_gladiator import stat_to_modiff


class PhysicalAttack(AttackWithMiss):
    def state_init(self) -> None:
        super().state_init()
        self.dmg: DiceRoll = DiceRoll(4)
        self.hit_roll.add_modif(stat_to_modiff(self.attacking.dexterity))
        self.hit_roll.add_modif(-stat_to_modiff(self.defending.dexterity))

    def hit_action(self):
        super().hit_action()
        self.defending.apply_physical_dmg(self.dmg)
