from game import Game
from gladiator import Gladiator
from equipment import Weapon, Armor

if __name__ == "__main__":
    g1 = Gladiator("Максимус", hp=40, strength=14, dexterity=15)
    g1.armEquipment(Weapon("Гладиус", damage_sides=8, is_slashing=True))
    g1.armEquipment(Armor("Кожаная броня", ac_bonus=2, damage_reduction=1))
    g1.armEquipment(Armor("Круглый Щит", ac_bonus=2))
    
    g2 = Gladiator("Спартак", hp=45, strength=18, dexterity=10)
    g2.armEquipment(Weapon("Огромный Молот", damage_sides=12, is_heavy=True))
    g2.armEquipment(Armor("Полу-латы", ac_bonus=4, damage_reduction=2))
    
    game = Game(g1, g2)
    
    print("Начало боя!")
    title = f"        {game.g1} | {game.g2}        "
    print("-" * len(title))
    print(title)
    print("-" * len(title))
    print()
    
    while game.g1.isAlive() and game.g2.isAlive():
        move = game.next_step()
        if move is not None:
            print(move.to_colorful_str())
        else:
            print("нет хода")
        print()
            
        # game.step % 4 == 0 значит, что прошел полный раунд
        if game.step % 4 == 0:
            title = f"        {game.g1} | {game.g2}        "
            print("-" * len(title))
            print(title)
            print("-" * len(title))
            print()
            
    print("\nБой окончен.")
    if game.g1.isAlive():
        print(f"Победил {game.g1.getName()}!")
    elif game.g2.isAlive():
        print(f"Победил {game.g2.getName()}!")
    else:
        print("Ничья, оба погибли!")

