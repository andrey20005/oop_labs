from __future__ import annotations
from typing import List, TYPE_CHECKING

from game_interfaces import MoveInterface
from dice import DiceRoll
from effects import Bleeding, Prone, Burning, OffBalance, DefensiveStance, StatusEffect

if TYPE_CHECKING:
    from gladiator import Gladiator

class AttackMove(MoveInterface):
    def __init__(self, attacker: Gladiator, defender: Gladiator, weapon_name: str, damage_sides: int, is_heavy: bool, is_slashing: bool, can_ignite: bool):
        self.attacker = attacker
        self.defender = defender
        self.weapon_name = weapon_name
        self.damage_sides = damage_sides
        
        self.is_heavy = is_heavy
        self.is_slashing = is_slashing
        self.can_ignite = can_ignite
        
        self._log = ""
        self._colorful_log = ""

    def apply(self) -> None:
        if not self.attacker.isAlive() or not self.defender.isAlive():
            self._log = f"Атака {self.attacker.getName()} прервана, цель мертва."
            self._colorful_log = f"Атака \033[96m{self.attacker.getName()}\033[0m прервана, цель \033[91mмертва\033[0m."
            return

        # 1. Задаем бросок на попадание
        roll = DiceRoll(20, modif=self.attacker.get_dexterity_modifier())
        if self.attacker.has_dexterity_disadvantage():
            roll.disadvantage()
        roll.roll()

        target_ac = self.defender.get_ac()
        
        if roll.is_critical_failure():
            self.attacker.add_status(OffBalance())
            self._log = f"{self.attacker.getName()} КРИТИЧЕСКИ промахивается [{self.weapon_name}] и теряет равновесие!"
            self._colorful_log = f"\033[96m{self.attacker.getName()}\033[0m \033[91mКРИТИЧЕСКИ промахивается\033[0m [\033[33m{self.weapon_name}\033[0m] и \033[35mтеряет равновесие\033[0m!"
            return

        if roll.last >= target_ac or roll.is_critical_success():
            # Попадание
            if self.is_heavy and not roll.is_critical_success():
                self.defender.add_status(OffBalance())
            
            dmg_roll = DiceRoll(self.damage_sides)
            if roll.is_critical_success():
                dmg_roll.advantage()
            dmg_roll.roll()

            raw_dmg = dmg_roll.last
            # Применяем снижение урона от брони
            reduction = self.defender.get_damage_reduction()
            actual_dmg = max(0, raw_dmg - reduction)

            self.defender.take_damage(actual_dmg)
            
            crit_str_plain = "КРИТИЧЕСКИ " if roll.is_critical_success() else ""
            crit_str_color = "\033[91mКРИТИЧЕСКИ \033[0m" if roll.is_critical_success() else ""
            
            log_parts = [f"{self.attacker.getName()} {crit_str_plain}попадает [{self.weapon_name}] по {self.defender.getName()} на {actual_dmg} урона."]
            color_parts = [f"\033[96m{self.attacker.getName()}\033[0m {crit_str_color}\033[92mпопадает\033[0m [\033[33m{self.weapon_name}\033[0m] по \033[96m{self.defender.getName()}\033[0m на \033[91m{actual_dmg} урона\033[0m."]

            # Эффекты оружия
            if self.is_slashing:
                self.defender.add_status(Bleeding())
                log_parts.append("Накладывает порез!")
                color_parts.append("\033[31mНакладывает порез!\033[0m")
            if self.is_heavy and roll.is_critical_success():
                self.defender.add_status(Prone())
                log_parts.append("Удар СБИВАЕТ С НОГ!")
                color_parts.append("\033[91mУдар СБИВАЕТ С НОГ!\033[0m")
            if self.can_ignite and roll.is_critical_success():
                self.defender.add_status(Burning())
                log_parts.append("Враг ПОДЖОЖЕН!")
                color_parts.append("\033[93mВраг ПОДЖОЖЕН!\033[0m")

            self._log = " ".join(log_parts)
            self._colorful_log = " ".join(color_parts)
        else:
            self._log = f"{self.attacker.getName()} промахивается [{self.weapon_name}] по {self.defender.getName()}."
            self._colorful_log = f"\033[96m{self.attacker.getName()}\033[0m \033[90mпромахивается\033[0m [\033[33m{self.weapon_name}\033[0m] по \033[96m{self.defender.getName()}\033[0m."

    def __str__(self) -> str:
        return self._log

    def to_colorful_str(self) -> str:
        return self._colorful_log


class DefensiveStanceMove(MoveInterface):
    def __init__(self, gladiator: Gladiator, weapon_name: str):
        self.gladiator = gladiator
        self.weapon_name = weapon_name
        self._log = ""
        self._colorful_log = ""

    def apply(self) -> None:
        self.gladiator.add_status(DefensiveStance())
        self._log = f"{self.gladiator.getName()} использует [{self.weapon_name}] чтобы встать в защитную стойку (+4 AC)."
        self._colorful_log = f"\033[96m{self.gladiator.getName()}\033[0m использует [\033[33m{self.weapon_name}\033[0m] чтобы \033[94mвстать в защитную стойку\033[0m (+4 AC)."

    def __str__(self) -> str:
        return self._log

    def to_colorful_str(self) -> str:
        return self._colorful_log


class HeavyAttackMove(AttackMove):
    def apply(self) -> None:
        if not self.attacker.isAlive() or not self.defender.isAlive():
            self._log = f"Силовая атака {self.attacker.getName()} прервана, цель мертва."
            self._colorful_log = f"Силовая атака \033[96m{self.attacker.getName()}\033[0m прервана, цель \033[91mмертва\033[0m."
            return

        # Силовая атака - всегда с помехой
        roll = DiceRoll(20, modif=self.attacker.get_dexterity_modifier())
        roll.disadvantage()
        if self.attacker.has_dexterity_disadvantage():
            roll.disadvantage()
        roll.roll()

        target_ac = self.defender.get_ac()
        
        if roll.is_critical_failure():
            self.attacker.add_status(OffBalance())
            self._log = f"{self.attacker.getName()} КРИТИЧЕСКИ промахивается силовой атакой [{self.weapon_name}] и теряет равновесие!"
            self._colorful_log = f"\033[96m{self.attacker.getName()}\033[0m \033[91mКРИТИЧЕСКИ промахивается силовой атакой\033[0m [\033[33m{self.weapon_name}\033[0m] и \033[35mтеряет равновесие\033[0m!"
            return

        if roll.last >= target_ac or roll.is_critical_success():
            if self.is_heavy and not roll.is_critical_success():
                self.defender.add_status(OffBalance())
            
            # Увеличенный урон для силовой атаки
            dmg_roll = DiceRoll(self.damage_sides)
            if roll.is_critical_success():
                dmg_roll.advantage()
            dmg_roll.roll()
            
            # Дополнительный кубик урона
            dmg_roll2 = DiceRoll(self.damage_sides)
            if roll.is_critical_success():
                dmg_roll2.advantage()
            dmg_roll2.roll()

            raw_dmg = dmg_roll.last + dmg_roll2.last
            reduction = self.defender.get_damage_reduction()
            actual_dmg = max(0, raw_dmg - reduction)

            self.defender.take_damage(actual_dmg)
            
            crit_str_plain = "КРИТИЧЕСКИ " if roll.is_critical_success() else ""
            crit_str_color = "\033[91mКРИТИЧЕСКИ \033[0m" if roll.is_critical_success() else ""
            
            log_parts = [f"{self.attacker.getName()} {crit_str_plain}попадает СИЛОВОЙ АТАКОЙ [{self.weapon_name}] по {self.defender.getName()} на {actual_dmg} урона."]
            color_parts = [f"\033[96m{self.attacker.getName()}\033[0m {crit_str_color}\033[92mпопадает СИЛОВОЙ АТАКОЙ\033[0m [\033[33m{self.weapon_name}\033[0m] по \033[96m{self.defender.getName()}\033[0m на \033[91m{actual_dmg} урона\033[0m."]

            if self.is_slashing:
                self.defender.add_status(Bleeding())
                log_parts.append("Накладывает глубокий порез!")
                color_parts.append("\033[31mНакладывает глубокий порез!\033[0m")
            if self.is_heavy and roll.is_critical_success():
                self.defender.add_status(Prone())
                log_parts.append("Удар СБИВАЕТ С НОГ!")
                color_parts.append("\033[91mУдар СБИВАЕТ С НОГ!\033[0m")
            if self.can_ignite and roll.is_critical_success():
                self.defender.add_status(Burning())
                log_parts.append("Враг ПОДЖОЖЕН!")
                color_parts.append("\033[93mВраг ПОДЖОЖЕН!\033[0m")

            self._log = " ".join(log_parts)
            self._colorful_log = " ".join(color_parts)
        else:
            self._log = f"{self.attacker.getName()} промахивается силовой атакой [{self.weapon_name}] по {self.defender.getName()}."
            self._colorful_log = f"\033[96m{self.attacker.getName()}\033[0m \033[90mпромахивается силовой атакой\033[0m [\033[33m{self.weapon_name}\033[0m] по \033[96m{self.defender.getName()}\033[0m."

class SkipTurnMove(MoveInterface):
    def __init__(self, reason: str):
        self._log = reason
        self._colorful_log = f"\033[94m{reason}\033[0m"

    def apply(self) -> None:
        pass

    def __str__(self) -> str:
        return self._log

    def to_colorful_str(self) -> str:
        return self._colorful_log


class PassiveMove(MoveInterface):
    def __init__(self, gladiator: Gladiator):
        self.gladiator = gladiator
        self._log = ""
        self._colorful_log = ""

    def apply(self) -> None:
        logs: list[str] = []
        logs_color: list[str] = []
        new_statuses: list[StatusEffect] = []
        for status in self.gladiator.statuses:
            res_plain, res_color = status.on_passive_tick(self.gladiator)
            if res_plain:
                logs.append(res_plain)
                logs_color.append(res_color)
            if status.duration > 0:
                new_statuses.append(status)
        self.gladiator.statuses = new_statuses
        
        if logs:
            self._log = " | ".join(logs)
            self._colorful_log = " | ".join(logs_color)
        else:
            self._log = f"{self.gladiator.getName()} ничего не происходит."
            self._colorful_log = f"\033[96m{self.gladiator.getName()}\033[0m \033[90mничего не происходит\033[0m."

    def __str__(self) -> str:
        return self._log

    def to_colorful_str(self) -> str:
        return self._colorful_log


class CompositeMove(MoveInterface):
    def __init__(self, moves: List[MoveInterface]):
        self.moves = moves
        self._log = ""
        self._colorful_log = ""

    def apply(self) -> None:
        logs: list[str] = []
        logs_color: list[str] = []
        for move in self.moves:
            move.apply()
            logs.append(f"  > {str(move)}")
            logs_color.append(f"  > {move.to_colorful_str()}")
        self._log = "\n".join(logs)
        self._colorful_log = "\n".join(logs_color)

    def __str__(self) -> str:
        return self._log

    def to_colorful_str(self) -> str:
        return self._colorful_log
