from abc import ABC, abstractmethod
from typing import Optional, Self


class MoveInterface(ABC):
    """Интерфейс для реализации игровых ходов гладиатора.

    Использует паттерн Command для поддержки отмены действий.
    """

    @abstractmethod
    def apply(self) -> None:
        """Применяет действие к игровому состоянию. Не меняет собственное состояние.
        
        Если в действии есть какая-то случайность она должны быть решена до этого.
        """
        pass

    @abstractmethod
    def __str__(self) -> str:
        """Краткое однострочное текстовое представление хода."""
        pass

    @abstractmethod
    def to_colorful_str(self) -> str:
        """Краткое однострочное текстовое представление хода c подсветкой ключевых слов с помощью escape кодов. 
        """
        pass


class EquipmentInterface(ABC):
    """Интерфейс для экипировки или снаряжения гладиатора."""

    @abstractmethod
    def getName(self) -> str:
        """Возвращает название предмета экипировки."""
        pass


class GladiatorInterface[MoveT: MoveInterface, EquipT: EquipmentInterface](ABC):
    """Интерфейс сущности гладиатора на арене.

    Generic интерфейс задаёт типы ходов и экипировки для реализаций.
    """

    @abstractmethod
    def getName(self) -> str:
        pass

    @abstractmethod
    def getMyNextMove(self, enemy: Self) -> Optional[MoveT]:
        pass

    @abstractmethod
    def getPassiveAction(self) -> Optional[MoveT]:
        pass

    @abstractmethod
    def isAlive(self) -> bool:
        pass

    @abstractmethod
    def armEquipment(self, equipment: EquipT) -> None:
        pass
