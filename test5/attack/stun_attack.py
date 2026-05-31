from attack.attack_with_miss import AttackWithMiss
from gladiator.stunned_gladiator import StunnedGladiator


class StunAttack(AttackWithMiss):
    def state_init(self) -> None:
        super().state_init()
        self.stun_step = 3
        self.lose_balence_diff = 12
    
    def hit_action(self) -> None:
        super().hit_action()
        if self.hit_roll.last_dice_only == 1:
            return
        elif self.hit_roll.last_dice_only == 20:
            if isinstance(self.defending, StunnedGladiator):
                self.defending.stun(self.stun_step) 
        else:
            if isinstance(self.defending, StunnedGladiator):
                self.defending.stun(self.stun_step) 
                if self.hit_roll.last >= self.lose_balence_diff:
                    self.defending.lose_balance()
