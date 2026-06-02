from equipment import Weapon, Armor

# Оружие
def sword() -> Weapon:
    return Weapon("Меч", damage_sides=8, is_slashing=True, can_defend=True)

def shield() -> Armor:
    return Armor("Щит", ac_bonus=2)

def full_plate() -> Armor:
    return Armor("Полные латы", ac_bonus=4, damage_reduction=3)

def twin_blades() -> Weapon:
    return Weapon("Парные клинки", damage_sides=6, is_slashing=True, is_twin=True, ac_bonus=1)

def torch() -> Weapon:
    return Weapon("Факел", damage_sides=4, can_ignite=True)

def club() -> Weapon:
    return Weapon("Дубина", damage_sides=6)

def heavy_hammer() -> Weapon:
    return Weapon("Волот", damage_sides=12, is_heavy=True, can_heavy_strike=True)

def leather_armor() -> Armor:
    return Armor("Кожаная броня", ac_bonus=2, damage_reduction=1)

def helmet() -> Armor:
    return Armor("Шлем гладиатора", ac_bonus=1)
