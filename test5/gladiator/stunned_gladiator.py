from attack.attack import Attack
from attack.physical_attack import PhysicalAttack
from gladiator.attacking_gladiator import AttackingGladiator


class StunnedGladiator(AttackingGladiator):
    def __init__(self):
        super().__init__()
        self._stun_step: int = 0
        self._lose_balance_step: int = 0
        self.lose_balance_debaff: int = -3
    
    def lose_balance(self, step: int = 1):
        self._lose_balance_step = max(self._lose_balance_step, step+1)

    def stun(self, step: int = 1):
        self._stun_step = max(self._stun_step, step+1)
    
    @property
    def dexterity(self) -> int:
        if self._lose_balance_step > 0 or self._stun_step > 0:
            return super().dexterity + self.lose_balance_debaff
        return super().dexterity
    
    def modify_attacks(self, attacks: list[Attack]) -> None:
        super().modify_attacks(attacks)
        if self._stun_step > 0:
            attacks[:] = [att for att in attacks if not isinstance(attacks, PhysicalAttack)]

    def update(self):
        super().update()
        self._stun_step = max(0, self._stun_step-1)
        self._lose_balance_step = max(0, self._lose_balance_step)
