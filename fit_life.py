# Проект FitLife - MVP версия 1.0


# 1. Знакомство
# TODO: Спроси у пользователя имя и сохрани в переменную user_name
while True:
    user_name = input("Введите своё имя : ").strip()
    if not user_name:
        print("Имя не может быть пустым \nПопробуйте eщё раз.")
    else:
        break

# TODO: Спроси возраст и сохрани в переменную user_age
# (не забудь преобразовать в число)
while True:
    user_age_str = input("Введите свой возраст: ")
    try:
        user_age = int(user_age_str)
        break  # если всё ок, выходим из цикла
    except ValueError:
        print("Введено не целое число. Попробуйте ещё раз.")

# 2. Сбор данных
# TODO: Запроси вес (в кг) и сохрани в user_weight (тип float)
while True:
    user_weight_str = input("Введите Ваш вес в килограммах: ")
    try:
        user_weight = float(user_weight_str)
        break
    except ValueError:
        print("Вы ввели не число. Попробуйте ещё раз.")

# TODO: Запроси рост (в метрах, например 1.75) и сохрани в user_height
# (тип float)
while True:
    user_height_str = input("Введите Ваш рост в метрах: ")
    try:
        user_height = float(user_height_str)
        break
    except ValueError:
        print("Вы ввели не число. Попробуйте ещё раз.")

# 3. Логика расчетов (Функции как "черный ящик": используем арифметику)
# Формула ИМТ: вес разделить на (рост в квадрате)
# TODO: Рассчитай bmi (Индекс массы тела)
# расчёт индекса массы тела


def bmi(user_weight, user_height):
    """Рассчёт индекса массы тела (ИМТ).

    ИМТ = вес (кг) / (рост (м) ** 2).

    Args:
        user_weight: Вес в килограммах (float).
        user_height: Рост в метрах (float).

    Returns:
        float: Значение ИМТ.
    """
    return (user_weight / (user_height ** 2))


# Подсчет воды: вес * 30 мл
# TODO: Рассчитай water_needed

# расчёт нормы потребления воды
# норма воды в мл
NORM_WATER = 30


def water_needed(user_weight):
    """Рассчитать суточную норму потребления воды по весу.

    Формула: (вес в кг * норма воды в мл/кг) / 1000 → литры.
    Args:
        user_weight (float): Вес человека в килограммах.

    Returns:
        float: Рекомендуемый суточный объём воды в литрах,
        округлённый до 2 знаков.
    """
    return round((user_weight * NORM_WATER) / 1000, 2)


# 4. Вывод красивого результата
# TODO: Используй f-строку, чтобы вывести приветствие,

print(f"Привет : {user_name}!")
# TODO: Выведи возраст, ИМТ (округленный до 1 знака) и норму воды.
print(f"Твой возраст : {user_age}.")
print(f"Твой ИМТ : {round(bmi(user_weight, user_height), 2)}.")
water_liters = water_needed(user_weight)
print(f"Твоя норма воды: {water_liters} л.")
print("Расчет окончен. Будьте здоровы!")
