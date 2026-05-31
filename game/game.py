from typing import Optional

from gladiator_interface import GladiatorInterface, EquipmentInterface, MoveInterface


class Game[
    GlagiatorT: GladiatorInterface[MoveInterface, EquipmentInterface]
]:
    """Общий класс игровой базовой логики.

    Поддерживает механику ходов вперед и назад (перемотку времени) за счет
    методов apply() и undo() у интерфейса ходов.

    Attributes:
        g1 (GladiatorT): Первый гладиатор.
        g2 (GladiatorT): Второй гладиатор.
        step (int): Текущий индекс шага игры (начиная с 0).
        moves (list[Optional[MoveInterface]]): История всех сделанных ходов. Элементы никак не могут меняться сами.
        max_steps (int): Максимально допустимое количество шагов.
    """
    def __init__(self, g1: GlagiatorT, g2: GlagiatorT, max_steps: int=500):
        """Инициализирует игровой цикл.

        Args:
            g1 (GladiatorT): Первый участник боя.
            g2 (GladiatorT): Второй участник боя.
            max_steps (int, optional): Лимит шагов для предотвращения бесконечной игры.
                По умолчанию 500.
        """
        self.g1 = g1 
        self.g2 = g2 
        self.step: int = 0 
        self.moves: list[Optional[MoveInterface]] = [] 
        self.max_steps: int = max_steps 
    
    def next_step(self) -> Optional[MoveInterface]:
        """Выполняет следующий шаг игры (новый или из истории перемотки)

        Returns:
            Optional[MoveInterface]: Объект сделанного хода. Может быть None, 
                если гладиатор пропустил ход или не совершил действий.

        Raises:
            ValueError: Если достигнут максимальный лимит шагов в игре.
        """
        if self.step >= self.max_steps: 
            raise ValueError("максимум шагов превышен")
        
        if self.step < len(self.moves):
            move = self.moves[self.step]
            if move is not None: 
                move.apply()
            self.step += 1
        else:
            phase = self.step % 4
            if phase == 0:    # ход первого гладиатора
                move = self.g1.getMyNextMove(self.g2)
            elif phase == 1:  # ход второго гладиатора
                move = self.g2.getMyNextMove(self.g1)
            elif phase == 2:  # пассивное действие первого гладиатора
                move = self.g1.getPassiveAction()
            else:             # пссивное действие второго гладиатора 
                move = self.g2.getPassiveAction()
            
            self.moves.append(move)
            if move is not None:
                move.apply()
            self.step += 1
            return move 

    def previous_step(self) -> None:
        """Отменяет последний сделанный шаг (перемотка назад).

        Raises:
            IndexError: Если игра находится на самом первом шаге (step == 0).
        """
        if self.step <= 0:
            raise IndexError("Невозможно сделать шаг назад: игра находится в начале")

        self.step -= 1
        move = self.moves[self.step]
        if move is not None:
            move.undo()
