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
    """расчёт индекса массы тела по формуле
       вес разделить на (рост в квадрате)
    """
    return user_weight / (pow(user_height, 1))


# Подсчет воды: вес * 30 мл
# TODO: Рассчитай water_needed

# расчёт нормы потребления воды
# норма воды в мл
NORM_WATER = 30


def water_needed(user_weight):
    """расчёт нормы потребления воды по формуле
        вес умножить 30 мл, далее привести число к литрам
    """
    return round((user_weight * NORM_WATER) / 1000, 2)


# 4. Вывод красивого результата
# TODO: Используй f-строку, чтобы вывести приветствие,
# например: "Привет, Иван!"
print(f"Привет : {user_name}!")
# TODO: Выведи возраст, ИМТ (округленный до 1 знака) и норму воды.
print(f"Твой возраст : {user_age}.")
print(f"Твой ИМТ : {round(bmi(user_weight, user_height), 2)}.")
print(f"Твоя норма воды : {water_needed(user_weight)} .")
print("Расчет окончен. Будьте здоровы!")
