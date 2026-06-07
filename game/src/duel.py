from typing import Any

from game import Game
from game_interfaces import GladiatorInterface

def run_duel[GladiatorT: GladiatorInterface[Any, Any, Any]](
        g1: GladiatorT, 
        g2: GladiatorT, 
        is_print: bool = True
        ) -> None:
    """Провести дуэль между гладиаторами.

    Attributes: 
        g1 (GladiatorT)
        is_print (bool): нужно ли печатать ведение боя.
    """
    game = Game(g1, g2)
    if is_print:
        print(f"--- НАЧАЛО БОЯ: {game.g1.get_name()} VS {game.g2.get_name()} ---")
        title = f"        {game.g1} | {game.g2}        "
        print("-" * len(title))
        print(title)
        print("-" * len(title))
        print()
    
    while game.g1.is_alive() and game.g2.is_alive():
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
        if game.g1.is_alive():
            print(f"\033[92mПобедил {game.g1.get_name()}!\033[0m")
        elif game.g2.is_alive():
            print(f"\033[92mПобедил {game.g2.get_name()}!\033[0m")
        else:
            print("\033[93mНичья, оба погибли!\033[0m")
        print()
