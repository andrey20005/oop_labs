from abc import ABC, abstractmethod
from typing import Optional

from strip_ansi import strip_ansi # type: ignore[reportMissingTypeStubs]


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
    def to_colorful_str(self) -> str:
        """Краткое однострочное текстовое представление хода c подсветкой ключевых слов с помощью escape кодов. 
        
        При правильной реализации метод __str__ должен возвращать это но без escape code.
        """
        pass

    def __str__(self) -> str:
        """Краткое однострочное текстовое представление хода."""
        return strip_ansi(self.to_colorful_str()) 


class EquipmentInterface(ABC):
    """Интерфейс для экипировки или снаряжения гладиатора."""

    @abstractmethod
    def get_name(self) -> str:
        """Возвращает название предмета экипировки."""
        pass


class GladiatorInterface[MoveT: MoveInterface, EquipT: EquipmentInterface, OpponentT: GladiatorInterface](ABC):
    """Интерфейс сущности гладиатора на арене.

    Generic интерфейс задаёт типы ходов и экипировки для реализаций.
    """

    @abstractmethod
    def get_name(self) -> str:
        """Имя гладиатора"""
        pass

    @abstractmethod
    def get_my_next_move(self, opponent: OpponentT) -> Optional[MoveT]:
        """Сделать следующий ход."""
        pass

    @abstractmethod
    def get_passive_action(self) -> Optional[MoveT]:
        """Сделать следующие пасивное действие. Обновление состояние со временем."""
        pass

    @abstractmethod
    def is_alive(self) -> bool:
        """Жив ли персонаж."""
        pass

    @abstractmethod
    def arm_equipment(self, equipment: EquipT) -> None:
        """Надеть новое снаряжение.
        
        Attributes:
            equipment (EquipT): Новое снаряжение.
        """
        pass
