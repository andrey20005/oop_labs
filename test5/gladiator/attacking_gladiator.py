from random import choice
from typing import Optional

from attack.attack import Attack
from gladiator.base_gladiator import BaseGladiator


class AttackingGladiator(BaseGladiator):
    def get_attacks(self) -> list[Attack]:
        return []

    def modify_attacks(self, attacks: list[Attack]) -> None:
        pass 

    def choose_an_attack(self, attacks: list[Attack]) -> Optional[Attack]:
        return choice(attacks)
    
    def get_attack(self) -> Optional[Attack]:
        attacks = self.get_attacks()
        self.modify_attacks(attacks)
        return self.choose_an_attack(attacks)
 