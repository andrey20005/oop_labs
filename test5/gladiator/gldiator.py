from gladiator.base_gladiator import BaseGladiator
from gladiator.burning_gladiator import BurningGladiator
from gladiator.stunned_gladiator import StunnedGladiator
from gladiator.wounded_gladiator import WoundedGladiator


class Gladiator(BurningGladiator, WoundedGladiator, StunnedGladiator, BaseGladiator):
    pass 
