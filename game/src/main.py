from game import Game

if __name__ == "__main__":
    g1 = ...
    
    g2 = ...
    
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

