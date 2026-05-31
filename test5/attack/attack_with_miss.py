from attack.attack import Attack
from dice import DiceRoll


class AttackWithMiss(Attack):
    def state_init(self) -> None:
        super().state_init()
        self.hit_roll: DiceRoll = DiceRoll(20)

    # вызываеться при попадании
    def hit_action(self) -> None:
        pass

    def action(self) -> None:
        super().action()
        if self.defending.check_hit(self.hit_roll):
            self.hit_action()
