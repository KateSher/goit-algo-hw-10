from __future__ import annotations

import pulp


def solve_production_lp() -> None:
    # Модель: максимізувати загальну кількість напоїв
    model = pulp.LpProblem("Drink_Production", pulp.LpMaximize)

    # Змінні (кількість одиниць продукції)
    lemonade = pulp.LpVariable("Lemonade", lowBound=0, cat="Integer")
    juice = pulp.LpVariable("Fruit_Juice", lowBound=0, cat="Integer")

    # Цільова функція
    model += lemonade + juice, "Total_Products"

    # Обмеження ресурсів
    model += 2 * lemonade + 1 * juice <= 100, "Water"
    model += 1 * lemonade <= 50, "Sugar"
    model += 1 * lemonade <= 30, "Lemon_Juice"
    model += 2 * juice <= 40, "Fruit_Puree"

    # Розв'язання
    model.solve(pulp.PULP_CBC_CMD(msg=False))

    status = pulp.LpStatus[model.status]
    total = int(pulp.value(model.objective)) if model.status == pulp.LpStatusOptimal else None

    print("Завдання 1: Оптимізація виробництва (PuLP)")
    print("-" * 60)
    print(f"Статус розв'язання: {status}")

    if model.status != pulp.LpStatusOptimal:
        print("Оптимальне рішення не знайдено.")
        return

    lemonade_val = int(pulp.value(lemonade))
    juice_val = int(pulp.value(juice))

    print(f"Лимонад:        {lemonade_val}")
    print(f"Фруктовий сік:  {juice_val}")
    print(f"Разом виробів:  {total}")
    print("-" * 60)

    # Контроль використання ресурсів
    used_water = 2 * lemonade_val + 1 * juice_val
    used_sugar = 1 * lemonade_val
    used_lemon = 1 * lemonade_val
    used_puree = 2 * juice_val

    print("Використання ресурсів:")
    print(f"Вода:           {used_water}/100")
    print(f"Цукор:          {used_sugar}/50")
    print(f"Лимонний сік:   {used_lemon}/30")
    print(f"Фруктове пюре:  {used_puree}/40")


if __name__ == "__main__":
    solve_production_lp()