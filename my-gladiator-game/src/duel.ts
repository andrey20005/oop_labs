import {type GladiatorFamily} from './game_interfaces'


export function duel<F extends GladiatorFamily<F>>(
    g1: F['Gladiator'], 
    g2: F['Gladiator'],
    showLog: boolean = true,
    max_steps: number = 100
) {
    if (showLog) {
        console.log(" --- Начало боя ---")
        console.log(g1)
        console.log(g2)
    }
    let step: number = 0
    while (g1.is_alive() && g2.is_alive() && step < max_steps) {
        step++
        let action: F['Action'] | null = null 
        switch (step % 4) {
            case 0: action = g1.next_move(g2)
            break
            case 1: action = g2.next_move(g1)
            break
            case 2: action = g1.passive_action()
            break
            case 3: action = g2.passive_action()
            break
        }
        action?.apply()
        if (showLog) {
            console.log(`ход номер: ${step}`)
            console.log(action ? action : "ничего не произошло")
        }
    }

    if (step >= max_steps) {
        console.log("Бой прерван: превышен лимит ходов.")
    } else if (showLog) {
        console.log("--- Бой окончен ---")
        console.log(`Победитель: ${g1.is_alive() ? g1.name : g2.name}`)
    }
}
