export interface Equipment {
    readonly name: string
}

export interface Action {
    readonly name: string
    apply(): void 
}

export interface Gladiator<F extends GladiatorFamily<F>> {
    readonly name: string
    next_move(opponent: F['Gladiator']): F['Action'] | null
    passive_action(): F['Action'] | null
    is_alive(): boolean
}

export interface GladiatorFamily<F extends GladiatorFamily<F>> {
    Equipment: Equipment
    Action: Action
    Gladiator: Gladiator<F>
}
