import type { Action, Equipment, Gladiator, GladiatorFamily } from "../game_interfaces";

export interface CoreEquipment extends Equipment {
}

export interface CoreAction extends Action {
}

export interface CoreGladiator<F extends CoreFamily<F>> extends Gladiator<F> {
  
}

export interface CoreFamily<F extends CoreFamily<F>> extends GladiatorFamily<F> {
  Equipment: CoreEquipment
  Action: CoreAction
  Gladiator: CoreGladiator<F>
}
