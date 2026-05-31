from gladiator.base_gladiator import BaseGladiator


class Attack:
    def __init__(self, attacking: BaseGladiator, defending: BaseGladiator):
        self.attacking: BaseGladiator = attacking
        self.defending: BaseGladiator = defending
        self.state_init()
    
    def state_init(self) -> None:
        self.name: str = "empty"

    def action(self) -> None:
        pass 
