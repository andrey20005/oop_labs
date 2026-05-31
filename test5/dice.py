from random import randint


class DiceRoll:
    def __init__(self, sides: int, quality: int=0, modif: int=0):
        self.sides: int = sides
        self.quality: int = quality
        self.modif: int = modif
        self.last: int = 0
        self.last_dice_only = 0
    
    def advantage(self):
        self.quality += 1
    
    def disadvantage(self):
        self.quality -= 1

    def add_modif(self, modif: int):
        self.modif += modif
    
    def roll(self):
        if self.quality < 0:
            self.last_dice_only = min(randint(1, self.sides) for _ in range(-self.quality+1))
        elif self.quality > 0:
            self.last_dice_only = max(randint(1, self.sides) for _ in range(self.quality+1))
        else:
            self.last_dice_only = randint(1, self.sides)
        self.last = self.last_dice_only + self.modif
        return self.last

    def __str__(self):
        res: list[str] = []
        if self.quality != 0:
            res.append(f"q+{self.quality}" if self.quality > 0 else f"q{self.quality}")
        if self.modif != 0:
            res.append(f"q+{self.modif}" if self.modif > 0 else f"q{self.modif}")
        return f"D{self.sides}({" ".join(res)})"
