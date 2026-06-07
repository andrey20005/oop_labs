from abc import ABC, abstractmethod
from random import choice
from typing import Any, Optional, override

from dice import Dice, DiceRoll
from game_interfaces import EquipmentInterface, GladiatorInterface, MoveInterface


class Effect(ABC):
    @abstractmethod
    def change_roll_to_hit(self, dice: Dice) -> bool:
        pass

class Move(MoveInterface):
    pass 


class BaseGladiator[EquipT: EquipmentInterface, EnemyT: BaseGladiator](GladiatorInterface[Move, EquipT, EnemyT], ABC):
    def __init__(self, name: str, hp: int, strength: int, dexterity: int):
        self.name: str = name
        self.max_hp: int = hp
        self.hp: int = hp
        self._strength: int = strength
        self._dexterity: int = dexterity
        self._equipments: list[Equipment] = []
        self._effects: list[Effect] = []
    
    def roll_to_hit(self) -> Optional[DiceRoll]:
        dice = Dice(20)
        is_can_hit = all(eff.change_roll_to_hit(dice) for eff in self._effects)
        is_can_hit = is_can_hit and all(eq.change_roll_to_hit(dice) for eq in self._equipments)
        if not is_can_hit:
            return None 
        return dice.roll()


class Equipment(EquipmentInterface):
    @abstractmethod
    def change_roll_to_hit(self, dice: Dice) -> bool:
        pass 
    
    @abstractmethod
    def get_possible_moves[GladiatorT: BaseGladiator[Any, Any]](self, owner: GladiatorT, enemy: GladiatorT) -> list[Move]:
        pass 


class Gladiator(BaseGladiator[Equipment, 'Gladiator']):
    @override
    def get_my_next_move(self, opponent: Gladiator) -> Optional[Move]:
        possible_moves: list[Move] = []
        for eq in self._equipments:
            possible_moves = possible_moves + eq.get_possible_moves(self, opponent)
        if len(possible_moves) == 0:
            return None
        return choice(possible_moves)
    
    @override
    def arm_equipment(self, equipment: Equipment):
        self._equipments.append(equipment)

    @override
    def is_alive(self):
        return self.hp > 0

    @override
    def get_name(self):
        return self.name
