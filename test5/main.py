from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum, auto
from random import choice, randint
from typing import Protocol


# =========================================================
# DICE
# =========================================================

class DiceRoll:
    def __init__(self, sides: int, quality: int = 0, modif: int = 0):
        self.sides: int = sides
        self.quality: int = quality
        self.modif: int = modif

        self.last: int = 0
        self.last_dice_only: int = 0

    def advantage(self) -> None:
        self.quality += 1

    def disadvantage(self) -> None:
        self.quality -= 1

    def add_modif(self, modif: int) -> None:
        self.modif += modif

    def roll(self) -> int:

        if self.quality < 0:
            self.last_dice_only = min(
                randint(1, self.sides)
                for _ in range(-self.quality + 1)
            )

        elif self.quality > 0:
            self.last_dice_only = max(
                randint(1, self.sides)
                for _ in range(self.quality + 1)
            )

        else:
            self.last_dice_only = randint(1, self.sides)

        self.last = self.last_dice_only + self.modif

        return self.last

    def __str__(self) -> str:

        res: list[str] = []

        if self.quality != 0:
            res.append(
                f"q+{self.quality}"
                if self.quality > 0
                else f"q{self.quality}"
            )

        if self.modif != 0:
            res.append(
                f"m+{self.modif}"
                if self.modif > 0
                else f"m{self.modif}"
            )

        return f"D{self.sides}({' '.join(res)})"


# =========================================================
# STATS
# =========================================================

class Stat(Enum):
    STRENGTH = auto()
    DEXTERITY = auto()
    CONSTITUTION = auto()


# =========================================================
# INTERACTIONS
# =========================================================

class Interaction:
    pass


@dataclass(slots=True)
class SlashAttempt(Interaction):
    attacker: Fighter
    target: Fighter

    attack_roll: DiceRoll
    damage_roll: DiceRoll

    hit: bool = False


@dataclass(slots=True)
class TurnEnd(Interaction):
    fighter: Fighter


# =========================================================
# CONSEQUENCES
# =========================================================

class Consequence(ABC):

    @abstractmethod
    def apply(self) -> None:
        pass


@dataclass(slots=True)
class Damage(Consequence):
    target: Fighter
    amount: int

    def apply(self) -> None:
        self.target.hp -= self.amount

        print(
            f"{self.target.name} получает "
            f"{self.amount} урона "
            f"(hp={self.target.hp})"
        )


@dataclass(slots=True)
class AddTrait(Consequence):
    target: Fighter
    trait: Trait

    def apply(self) -> None:
        self.target.add_trait(self.trait)

        print(
            f"{self.target.name} получает "
            f"{self.trait.__class__.__name__}"
        )


# =========================================================
# TRAITS
# =========================================================

class Trait(ABC):

    owner: Fighter

    def react(
        self,
        interaction: Interaction,
        consequences: list[Consequence]
    ) -> None:
        pass


# =========================================================
# ACTIONS
# =========================================================

class Action(ABC):

    @abstractmethod
    def perform(self) -> None:
        pass


class SlashAction(Action):

    def __init__(self, attacker: Fighter, target: Fighter):
        self.attacker = attacker
        self.target = target

    def perform(self) -> None:

        interaction = SlashAttempt(
            attacker=self.attacker,
            target=self.target,
            attack_roll=DiceRoll(20),
            damage_roll=DiceRoll(6)
        )

        consequences: list[Consequence] = []

        # атакующий реагирует
        self.attacker.react(interaction, consequences)

        # защищающийся реагирует
        self.target.react(interaction, consequences)

        # бросок попадания
        attack_result = interaction.attack_roll.roll()

        print(
            f"{self.attacker.name} атакует "
            f"{self.target.name}: "
            f"{interaction.attack_roll} -> {attack_result}"
        )

        if attack_result >= 10:
            interaction.hit = True

        if not interaction.hit:
            print("Промах")
            return

        # базовый урон
        damage = interaction.damage_roll.roll()

        consequences.append(
            Damage(self.target, damage)
        )

        # применяем последствия
        for consequence in consequences:
            consequence.apply()


# =========================================================
# BRAINS
# =========================================================

class Brain(Protocol):

    def choose_action(
        self,
        fighter: Fighter,
        enemy: Fighter
    ) -> Action:
        ...


class RandomBrain:

    def choose_action(
        self,
        fighter: Fighter,
        enemy: Fighter
    ) -> Action:

        actions = fighter.available_actions(enemy)

        return choice(actions)


# =========================================================
# FIGHTER
# =========================================================

@dataclass
class Fighter:
    name: str
    brain: Brain

    hp: int = 10

    stats: dict[Stat, int] = field(default_factory=lambda: {
        Stat.STRENGTH: 10,
        Stat.DEXTERITY: 10,
        Stat.CONSTITUTION: 10,
    })

    traits: list[Trait] = field(default_factory=list)

    def add_trait(self, trait: Trait) -> None:
        trait.owner = self
        self.traits.append(trait)

    def react(
        self,
        interaction: Interaction,
        consequences: list[Consequence]
    ) -> None:

        for trait in list(self.traits):
            trait.react(interaction, consequences)

    def available_actions(
        self,
        enemy: Fighter
    ) -> list[Action]:

        return [
            SlashAction(self, enemy)
        ]


# =========================================================
# TRAIT IMPLEMENTATIONS
# =========================================================

class Sword(Trait):

    def react(
        self,
        interaction: Interaction,
        consequences: list[Consequence]
    ) -> None:

        if not isinstance(interaction, SlashAttempt):
            return

        if interaction.attacker != self.owner:
            return

        interaction.damage_roll.add_modif(2)


class Blind(Trait):

    def react(
        self,
        interaction: Interaction,
        consequences: list[Consequence]
    ) -> None:

        if not isinstance(interaction, SlashAttempt):
            return

        if interaction.attacker != self.owner:
            return

        interaction.attack_roll.disadvantage()


class Burning(Trait):

    def __init__(self, turns: int = 3):
        self.turns = turns

    def react(
        self,
        interaction: Interaction,
        consequences: list[Consequence]
    ) -> None:

        if not isinstance(interaction, TurnEnd):
            return

        if interaction.fighter != self.owner:
            return

        self.owner.hp -= 1
        self.turns -= 1

        print(
            f"{self.owner.name} горит "
            f"(hp={self.owner.hp})"
        )

        if self.turns <= 0:
            self.owner.traits.remove(self)


class SharpBlade(Trait):

    def react(
        self,
        interaction: Interaction,
        consequences: list[Consequence]
    ) -> None:

        if not isinstance(interaction, SlashAttempt):
            return

        if interaction.attacker != self.owner:
            return

        consequences.append(
            AddTrait(
                interaction.target,
                Burning()
            )
        )


# =========================================================
# BATTLE
# =========================================================

class Battle:

    def turn(
        self,
        fighter: Fighter,
        enemy: Fighter
    ) -> None:

        action = fighter.brain.choose_action(
            fighter,
            enemy
        )

        action.perform()

        fighter.react(
            TurnEnd(fighter),
            []
        )


# =========================================================
# DEMO
# =========================================================

a = Fighter(
    name="Maximus",
    brain=RandomBrain()
)

b = Fighter(
    name="Commodus",
    brain=RandomBrain()
)

a.add_trait(Sword())
a.add_trait(SharpBlade())

b.add_trait(Blind())

battle = Battle()

for _ in range(3):

    battle.turn(a, b)

    if b.hp <= 0:
        break

    battle.turn(b, a)

    if a.hp <= 0:
        break
    