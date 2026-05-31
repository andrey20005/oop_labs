from abc import ABC, abstractmethod
from typing import Optional, Self


class MoveInterface(ABC):
    """Интерфейс для реализации игровых ходов гладиатора.
    
    Использует паттерн Command для поддержки отмены действий.
    После возврата из getMyNextMove(), не должен никак меняться.
    Если действие поразумевает бросок кубика, кубик должен быть брошен до выхода из getMyNextMove()
    """

    @abstractmethod
    def getName(self) -> str:
        """Возвращает название действия.

        Returns:
            str: Уникальное имя или текстовое описание хода.
        """
        pass 

    @abstractmethod
    def apply(self) -> None:
        """Применяет действие к игровому состоянию. Не меняет своё состояние."""
        pass 

    @abstractmethod
    def undo(self) -> None:
        """Отменяет действие и возвращает игровое состояние назад. Не меняет своё состояние."""
        pass 


class EquipmentInterface(ABC):
    """Интерфейс для экипировки или снаряжения гладиатора."""

    @abstractmethod
    def getName(self) -> str:
        """Возвращает название предмета экипировки.

        Returns:
            str: Название предмета.
        """
        pass 


class GladiatorInterface[MoveT: MoveInterface, EquipT: EquipmentInterface](ABC):
    """Интерфейс сущности гладиатора на арене.

    Использует обобщенные типы (Generics) для жесткой привязки конкретного
    типа доступных ходов и экипировки в классах-наследниках.
    """

    @abstractmethod
    def getName(self) -> str:
        """Возвращает имя гладиатора.

        Returns:
            str: Имя персонажа.
        """
        pass
    
    @abstractmethod
    def getMyNextMove(self, enemy: Self) -> Optional[MoveT]:
        """Выбирает или рассчитывает следующее действие против конкретного врага. Чистый метод, не меняет состояние. 

        Args:
            enemy: Текущий противник.

        Returns:
            Optional[MoveT]: Объект действия, готовый к применению, 
                или None, если гладиатор пропускает ход/не может действовать.
        """
        pass

    @abstractmethod
    def getPassiveAction(self) -> Optional[MoveT]:
        pass

    @abstractmethod
    def isAlive(self) -> bool:
        """Проверяет, жив ли еще гладиатор.

        Returns:
            bool: True, если гладиатор боеспособен, иначе False.
        """
        pass

    @abstractmethod
    def armEquipment(self, equipment: EquipT) -> None:
        """Экипирует гладиатора указанным предметом снаряжения.

        Args:
            equipment: Предмет, соответствующий допустимому типу экипировки EquipT.
        """
        pass
