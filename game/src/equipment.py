from __future__ import annotations
from typing import List, TYPE_CHECKING

from game_interfaces import EquipmentInterface, MoveInterface
from moves import AttackMove, CompositeMove, DefensiveStanceMove, HeavyAttackMove

if TYPE_CHECKING:
    from gladiator import Gladiator

class BaseEquipment(EquipmentInterface):
    def __init__(self, name: str):
        self._name = name

    def getName(self) -> str:
        return self._name

    def get_ac_bonus(self) -> int:
        """Бонус к классу доспеха от предмета."""
        return 0

    def get_damage_reduction(self) -> int:
        """Снижение чистого входящего урона (поглощение броней)."""
        return 0

    def get_available_attacks(self, attacker: Gladiator, defender: Gladiator) -> List[MoveInterface]:
        """Генерирует доступные ходы от лица этого предмета."""
        return []


class Armor(BaseEquipment):
    def __init__(self, name: str, ac_bonus: int = 0, damage_reduction: int = 0):
        super().__init__(name)
        self.ac_bonus = ac_bonus
        self.damage_reduction = damage_reduction

    def get_ac_bonus(self) -> int:
        return self.ac_bonus

    def get_damage_reduction(self) -> int:
        return self.damage_reduction


class Weapon(BaseEquipment):
    def __init__(
            self, name: str, damage_sides: int, is_heavy: bool = False, 
            is_slashing: bool = False, can_ignite: bool = False, 
            is_twin: bool = False, ac_bonus: int = 0, 
            can_defend: bool = False, can_heavy_strike: bool = False
            ):
        """
        Args:
            damage_sides: Кол-во граней кубика урона (напр 8 - это 1d8)
            is_heavy: Тяжелое. При крит. успехе вешает Prone (сбитие с ног).
            is_slashing: Режущее. При попадании накладывает Bleeding.
            can_ignite: Огненное. При крит. успехе вешает Burning.
            is_twin: Означает Парные клинки. Удар будет двойным.
            ac_bonus: Пассивный бонус к защите.
            can_defend: Может ли вставать в защитную позицию.
            can_heavy_strike: Может ли наносить двойной силовый урон с вероятностью промаха.
        """
        super().__init__(name)
        self.damage_sides = damage_sides
        self.is_heavy = is_heavy
        self.is_slashing = is_slashing
        self.can_ignite = can_ignite
        self.is_twin = is_twin
        self.ac_bonus = ac_bonus
        self.can_defend = can_defend
        self.can_heavy_strike = can_heavy_strike

    def get_ac_bonus(self) -> int:
        return self.ac_bonus

    def get_available_attacks(self, attacker: Gladiator, defender: Gladiator) -> List[MoveInterface]:
        attacks: List[MoveInterface] = []
        if self.is_twin:
            move1 = AttackMove(attacker, defender, self._name + " (Лев)", self.damage_sides, self.is_heavy, self.is_slashing, self.can_ignite)
            move2 = AttackMove(attacker, defender, self._name + " (Прав)", self.damage_sides, self.is_heavy, self.is_slashing, self.can_ignite)
            attacks.append(CompositeMove([move1, move2]))
        else:
            attacks.append(AttackMove(attacker, defender, self._name, self.damage_sides, self.is_heavy, self.is_slashing, self.can_ignite))
            
        if self.can_defend:
            attacks.append(DefensiveStanceMove(attacker, self._name))
            
        if self.can_heavy_strike:
            attacks.append(HeavyAttackMove(attacker, defender, self._name, self.damage_sides, self.is_heavy, self.is_slashing, self.can_ignite))
            
        return attacks
