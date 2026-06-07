from random import randint 


class DiceRoll:
    """Класс результат броска кубика.

    Attributes:
        sides (int): Количество граней у игральной кости.
        modif (int): Числовой модификатор, добавляемый к итоговому результату броска.
        side (int): Выпавшая сторона.
    """
    def __init__(self, sides: int, side: int, modif: int):
        self.sides: int = sides
        self.modif: int = modif
        self.side: int = side
    
    @property
    def value(self) -> int:
        """Значение броска кубика, сторона+модификатор"""
        return self.side + self.modif
    
    @property
    def is_critical_success(self) -> bool:
        """Критический ли это успех."""
        return self.side == self.sides
    
    @property
    def is_critical_failure(self) -> bool:
        """Критический ли это промах."""
        return self.side == 1

    def __str__(self):
        return f"К{self.sides}({self.side}+{self.modif})"


class Dice:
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
    
    def advantage(self) -> None:
        """Добавляет преимущество, увеличивает качество броска на единицу."""
        self.quality += 1
    
    def disadvantage(self) -> None:
        """Добавляет помеху, уменьшает качество броска на единицу."""
        self.quality -= 1

    def add_modif(self, modif: int) -> None:
        """Добавляет значение к текущему модификатору броска."""
        self.modif += modif
    
    def roll(self) -> DiceRoll:
        """Совершает бросок кости с учетом текущего качества.

        При отрицательном качестве бросается несколько костей и выбирается наименьшая.
        При положительном качестве бросается несколько костей и выбирается наибольшая.
        """
        if self.quality < 0:
            side = min(randint(1, self.sides) for _ in range(-self.quality + 1))
        elif self.quality > 0:
            side = max(randint(1, self.sides) for _ in range(self.quality + 1))
        else:
            side = randint(1, self.sides)
        return DiceRoll(self.sides, side, self.modif)

    def __str__(self):
        res: list[str] = []
        if self.quality != 0:
            res.append(f"q+{self.quality}" if self.quality > 0 else f"q{self.quality}")
        if self.modif != 0:
            res.append(f"q+{self.modif}" if self.modif > 0 else f"q{self.modif}")
        return f"D{self.sides}({" ".join(res)})"