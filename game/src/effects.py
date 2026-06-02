from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from gladiator import Gladiator

class StatusEffect(ABC):
    def __init__(self, name: str, duration: int):
        self.name: str = name
        self.duration: int = duration

    @abstractmethod
    def on_passive_tick(self, gladiator: Gladiator) -> tuple[str, str]:
        """Вызывается каждый ход в пассивной фазе. Должно вернуть (plain_text, colorful_text)."""
        pass

    def get_dexterity_disadvantage(self) -> bool:
        return False

    def can_act(self) -> bool:
        return True

    def get_ac_bonus(self) -> int:
        return 0

class DefensiveStance(StatusEffect):
    def __init__(self):
        super().__init__("DefensiveStance", duration=1)

    def on_passive_tick(self, gladiator: Gladiator) -> tuple[str, str]:
        self.duration -= 1
        plain = f"[{gladiator.getName()}] выходит из защитной стойки."
        colorful = f"[\033[96m{gladiator.getName()}\033[0m] \033[90mвыходит из защитной стойки\033[0m."
        return plain, colorful

    def get_ac_bonus(self) -> int:
        return 4

class Burning(StatusEffect):
    def __init__(self, strength: int = 3):
        super().__init__("Burning", duration=strength)
        self.strength = strength

    def on_passive_tick(self, gladiator: Gladiator) -> tuple[str, str]:
        damage = self.strength
        gladiator.take_damage(damage)
        self.strength -= 1
        self.duration -= 1
        plain = f"Огонь обжигает [{gladiator.getName()}] на {damage} урона."
        colorful = f"\033[93mОгонь обжигает\033[0m [\033[96m{gladiator.getName()}\033[0m] на \033[91m{damage} урона\033[0m."
        return plain, colorful

class Bleeding(StatusEffect):
    def __init__(self, duration: int = 3, damage: int = 2):
        super().__init__("Bleeding", duration=duration)
        self.damage = damage

    def on_passive_tick(self, gladiator: Gladiator) -> tuple[str, str]:
        gladiator.take_damage(self.damage)
        self.duration -= 1
        plain = f"[{gladiator.getName()}] истекает кровью на {self.damage} урона."
        colorful = f"[\033[96m{gladiator.getName()}\033[0m] \033[31mистекает кровью\033[0m на \033[91m{self.damage} урона\033[0m."
        return plain, colorful

class OffBalance(StatusEffect):
    def __init__(self):
        super().__init__("OffBalance", duration=1)

    def on_passive_tick(self, gladiator: Gladiator) -> tuple[str, str]:
        self.duration -= 1
        plain = f"[{gladiator.getName()}] восстанавливает равновесие."
        colorful = f"[\033[96m{gladiator.getName()}\033[0m] \033[92mвосстанавливает равновесие\033[0m."
        return plain, colorful

class Prone(StatusEffect):
    def __init__(self):
        super().__init__("Prone", duration=1)

    def on_passive_tick(self, gladiator: Gladiator) -> tuple[str, str]:
        self.duration -= 1
        plain = f"[{gladiator.getName()}] понимается на ноги."
        colorful = f"[\033[96m{gladiator.getName()}\033[0m] \033[92mпонимается на ноги\033[0m."
        return plain, colorful

    def get_dexterity_disadvantage(self) -> bool:
        return True

    def can_act(self) -> bool:
        return False
