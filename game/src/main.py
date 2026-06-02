from game import Game
from gladiator import Gladiator
import arsenal
from duel import run_duel

if __name__ == "__main__":
    # Бой 1: Классика (Щит и Меч против Молота и Лат)
    g1 = Gladiator("Максимус", hp=40, strength=14, dexterity=15)
    g1.armEquipment(arsenal.sword())
    g1.armEquipment(arsenal.leather_armor())
    g1.armEquipment(arsenal.shield())
    
    g2 = Gladiator("Спартак", hp=45, strength=18, dexterity=10)
    g2.armEquipment(arsenal.heavy_hammer())
    g2.armEquipment(arsenal.full_plate())
    
    run_duel(Game(g1, g2))
    
    print() 
    # Бой 2: Юркий с парными клинками против Варвара с факелом
    g3 = Gladiator("Ассасин", hp=35, strength=12, dexterity=18)
    g3.armEquipment(arsenal.twin_blades())
    g3.armEquipment(arsenal.leather_armor())
    
    g4 = Gladiator("Варвар", hp=50, strength=16, dexterity=12)
    g4.armEquipment(arsenal.torch())
    g4.armEquipment(arsenal.club())
    g4.armEquipment(arsenal.helmet())
    
    run_duel(Game(g3, g4))

