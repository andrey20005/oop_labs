from game import Game
from gladiator import Gladiator

def run_duel(game: Game[Gladiator], is_print: bool = True) -> None:
    """Провести дуэль между гладиаторами.

    Attributes: 
        game (Game[Gladiator]): экземпляр игры с гладиаторами.
        is_print (bool): нужно ли печатать ведение боя.
    """
    if is_print:
        print(f"--- НАЧАЛО БОЯ: {game.g1.getName()} VS {game.g2.getName()} ---")
        title = f"        {game.g1} | {game.g2}        "
        print("-" * len(title))
        print(title)
        print("-" * len(title))
        print()
    
    while game.g1.isAlive() and game.g2.isAlive():
        move = game.next_step()
        if is_print:
            if move is not None:
                print(move.to_colorful_str())
            else:
                print("нет хода")
            print()
            # Печатаем итоги раунда (когда оба сходили и отработали пассивки)
            if game.step % 4 == 0:
                print()
                title = f"        {game.g1} | {game.g2}        "
                print("-" * len(title))
                print(title)
                print("-" * len(title))
                print()

    if is_print:
        print("\n--- БОЙ ОКОНЧЕН ---")
        if game.g1.isAlive():
            print(f"\033[92mПобедил {game.g1.getName()}!\033[0m")
        elif game.g2.isAlive():
            print(f"\033[92mПобедил {game.g2.getName()}!\033[0m")
        else:
            print("\033[93mНичья, оба погибли!\033[0m")
        print()
