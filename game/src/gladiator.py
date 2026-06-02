from __future__ import annotations
import random
from typing import List, Optional

from game_interfaces import GladiatorInterface, EquipmentInterface, MoveInterface
from effects import StatusEffect, Burning
from equipment import BaseEquipment
from moves import PassiveMove, SkipTurnMove, AttackMove

class Gladiator(GladiatorInterface[MoveInterface, EquipmentInterface]):
    def __init__(self, name: str, hp: int, strength: int, dexterity: int):
        self.name = name
        self.max_hp = hp
        self.hp = hp
        self.strength = strength
        self.dexterity = dexterity
        
        self.equipment: List[BaseEquipment] = []
        self.statuses: List[StatusEffect] = []

    def getName(self) -> str:
        return self.name

    def __str__(self) -> str:
        return f"{self.name} (HP: {self.hp}/{self.max_hp})"

    def isAlive(self) -> bool:
        return self.hp > 0

    def get_dexterity_modifier(self) -> int:
        return (self.dexterity - 10) // 2

    def get_strength_modifier(self) -> int:
        return (self.strength - 10) // 2

    def take_damage(self, amount: int) -> None:
        self.hp = max(0, self.hp - amount)

    def add_status(self, effect: StatusEffect) -> None:
        if isinstance(effect, Burning): # отвратительно, логика эфекта в гладиаторе 
            for e in self.statuses:
                if isinstance(e, Burning):
                    e.duration = max(e.duration, effect.duration)
                    e.strength = max(e.strength, effect.strength)
                    return
        # Для других статусов (в т.ч. Bleeding) просто добавляем новый (стакаются)
        self.statuses.append(effect)

    def has_dexterity_disadvantage(self) -> bool:
        return any(s.get_dexterity_disadvantage() for s in self.statuses)

    def get_ac(self) -> int:
        base_ac = 10 + self.get_dexterity_modifier()
        return base_ac + sum(e.get_ac_bonus() for e in self.equipment) + sum(s.get_ac_bonus() for s in self.statuses)

    def get_damage_reduction(self) -> int:
        return sum(e.get_damage_reduction() for e in self.equipment)

    def armEquipment(self, equipment: EquipmentInterface) -> None:
        if isinstance(equipment, BaseEquipment):
            self.equipment.append(equipment)
        else:
            raise TypeError("Ожидается объект BaseEquipment")

    def getPassiveAction(self) -> Optional[MoveInterface]:
        if not self.isAlive():
            return None
        return PassiveMove(self)

    def getMyNextMove(self, enemy: GladiatorInterface[MoveInterface, EquipmentInterface]) -> Optional[MoveInterface]:
        if not isinstance(enemy, Gladiator):
            return None
        if not self.isAlive():
            return None

        # Проверка возможности двигаться
        for status in self.statuses:
            if not status.can_act():
                return SkipTurnMove(f"{self.getName()} пропустил ход из-за статуса: {status.name}.")

        attacks: List[MoveInterface] = []
        for eq in self.equipment:
            attacks.extend(eq.get_available_attacks(self, enemy))
        
        # Если нет оружия - бьем кулаками
        if not attacks:
            attacks = [AttackMove(self, enemy, "Кулаки", 4, is_heavy=False, is_slashing=False, can_ignite=False)]

        return random.choice(attacks)
