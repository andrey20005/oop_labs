/**
 * Результат броска игральной кости.
 * Неизменяемый (immutable) объект, фиксирующий состояние после броска.
 */
export class DiceRoll {
  public readonly sides: number;
  public readonly face: number;
  public readonly modifier: number;

  constructor(sides: number, face: number, modifier: number = 0) {
    if (!Number.isInteger(sides) || sides < 1) {
      throw new Error('Количество граней должно быть целым числом >= 1');
    }
    if (!Number.isInteger(face) || face < 1 || face > sides) {
      throw new Error(`Выпавшая грань должна быть в диапазоне от 1 до ${sides}`);
    }

    this.sides = sides;
    this.face = face;
    this.modifier = modifier;
  }

  /** Итоговое значение броска (грань + модификатор) */
  get total(): number {
    return this.face + this.modifier;
  }

  /** Критический успех (выпала максимальная грань) */
  get isCriticalSuccess(): boolean {
    return this.face === this.sides;
  }

  /** Критический промах (выпала единица) */
  get isCriticalFailure(): boolean {
    return this.face === 1;
  }

  toString(): string {
    const modStr = this.modifier >= 0 ? `+${this.modifier}` : `${this.modifier}`;
    return `К${this.sides}(${this.face}+${modStr})`;
  }
}

/**
 * Конфигуратор и симулятор броска игральной кости.
 * Поддерживает преимущество/помеху и модификаторы.
 * Предназначен для однократного использования (состояние не сбрасывается автоматически после roll()).
 */
export class Dice {
  public readonly sides: number;
  private _quality: number = 0;
  private _modifier: number = 0;

  constructor(sides: number) {
    if (!Number.isInteger(sides) || sides < 1) {
      throw new Error('Количество граней должно быть целым числом >= 1');
    }
    this.sides = sides;
  }

  /** Текущий уровень качества броска (положительный — преимущество, отрицательный — помеха) */
  get quality(): number { return this._quality; }

  /** Текущий числовой модификатор */
  get modifier(): number { return this._modifier; }

  /** Добавить преимущество (увеличивает качество на 1) */
  advantage(): this {
    this._quality++;
    return this;
  }

  /** Добавить помеху (уменьшает качество на 1) */
  disadvantage(): this {
    this._quality--;
    return this;
  }

  /** Добавить модификатор к итоговому результату */
  addModifier(value: number): this {
    this._modifier += value;
    return this;
  }

  /**
   * Совершает бросок с учётом накопленного качества и модификаторов.
   * При качестве != 0 бросается N+1 костей, где N = |quality|.
   */
  roll(): DiceRoll {
    const count = Math.abs(this._quality) + 1;
    let resultFace = this._randomFace();

    for (let i = 1; i < count; i++) {
      const next = this._randomFace();
      resultFace = this._quality > 0
        ? Math.max(resultFace, next)
        : Math.min(resultFace, next);
    }

    return new DiceRoll(this.sides, resultFace, this._modifier);
  }

  /** Генерация случайного числа от 1 до sides */
  private _randomFace(): number {
    return Math.floor(Math.random() * this.sides) + 1;
  }

  toString(): string {
    const tags: string[] = [];
    if (this._quality !== 0) {
      tags.push(this._quality > 0 ? `adv+${this._quality}` : `dis${this._quality}`);
    }
    if (this._modifier !== 0) {
      const modStr = this._modifier > 0 ? `+${this._modifier}` : `${this._modifier}`;
      tags.push(`mod${modStr}`);
    }
    const suffix = tags.length > 0 ? ` (${tags.join(', ')})` : '';
    return `D${this.sides}${suffix}`;
  }
}
