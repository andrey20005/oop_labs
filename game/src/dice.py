from random import randint 


class DiceRoll:
    """Класс для симуляции бросков игральных костей с модификаторами и качеством.

    Поддерживает механику преимущества и помехи (качество броска),
    а также добавление числовых модификаторов к результату броска.
    Экземпляр кости предназначен для однократного броска.

    Attributes:
        sides (int): Количество граней у игральной кости.
        quality (int): Качество броска. Положительное — преимущество, отрицательное — помеха.
        modif (int): Числовой модификатор, добавляемый к итоговому результату броска.
        is_roll (bool): Флаг, указывающий, был ли уже совершен бросок кости.
    """

    def __init__(self, sides: int, quality: int = 0, modif: int = 0):
        """Инициализирует экземпляр кости.

        Args:
            sides (int): Количество граней кости.
            quality (int, optional): Начальное качество броска. По умолчанию 0.
            modif (int, optional): Начальный числовой модификатор. По умолчанию 0.
        """
        self.sides: int = sides
        self.quality: int = quality
        self.modif: int = modif
        self.is_roll: bool = False
        self._last: int = 0
        self._last_dice_only: int = 0
    
    @property
    def last(self) -> int:
        """Возвращает итоговый результат броска (значение кости + модификатор).

        Returns:
            int: Суммарный результат броска.

        Raises:
            ValueError: Если кость еще не была брошена через метод roll().
        """
        if not self.is_roll:
            raise ValueError("кость еще не брошена")
        return self._last_dice_only + self.modif
    
    @property
    def last_dice_only(self) -> int:
        """Возвращает чистый результат выпадения на самой кости без модификаторов.

        Returns:
            int: Значение, выпавшее на кубике (с учетом качества).

        Raises:
            ValueError: Если кость еще не была брошена через метод roll().
        """
        if not self.is_roll:
            raise ValueError("кость еще не брошена")
        return self._last_dice_only
    
    def advantage(self) -> None:
        """Добавляет преимущество, увеличивает качество броска на единицу."""
        self.quality += 1
    
    def disadvantage(self) -> None:
        """Добавляет помеху, уменьшает качество броска на единицу."""
        self.quality -= 1

    def add_modif(self, modif: int) -> None:
        """Добавляет значение к текущему модификатору броска.

        Args:
            modif (int): Числовое значение, увеличивающее или уменьшающее модификатор.
        """
        self.modif += modif
    
    def roll(self) -> None:
        """Совершает бросок кости с учетом текущего качества.

        При отрицательном качестве бросается несколько костей и выбирается наименьшая.
        При положительном качестве бросается несколько костей и выбирается наибольшая.

        Raises:
            ValueError: Если кость уже была брошена ранее.
        """
        if self.is_roll:
            raise ValueError("кость уже брошена")
        
        if self.quality < 0:
            self._last_dice_only = min(randint(1, self.sides) for _ in range(-self.quality + 1))
        elif self.quality > 0:
            self._last_dice_only = max(randint(1, self.sides) for _ in range(self.quality + 1))
        else:
            self._last_dice_only = randint(1, self.sides)
        self.is_roll = True

    def is_critical_success(self) -> bool:
        return self.last_dice_only == self.sides
    
    def is_critical_failure(self) -> bool:
        return self.last_dice_only == 1

    def __str__(self):
        if not self.is_roll:
            res: list[str] = []
            if self.quality != 0:
                res.append(f"q+{self.quality}" if self.quality > 0 else f"q{self.quality}")
            if self.modif != 0:
                res.append(f"q+{self.modif}" if self.modif > 0 else f"q{self.modif}")
            return f"D{self.sides}({" ".join(res)})"
        else:
            return f"D{self.sides}({self.last})"