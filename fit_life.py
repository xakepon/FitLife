# Проект FitLife - MVP версия 1.0

# Запрос у пользователя его имени
while True:
    user_name = input("Введите своё имя : ").strip()
    if not user_name:
        print("Имя не может быть пустым \nПопробуйте eщё раз.")
    else:
        break

AGE_MIN = 18
AGE_MAX = 45

# Запрос у пользователя его возраста
while True:
    user_age_str = input("Введите свой возраст: ")
    try:
        user_age = int(user_age_str)
        if AGE_MIN <= user_age <= AGE_MAX:
            break  # всё ок: число и в диапазоне → выходим из цикла
        else:
            print(f"Возраст должен быть от {AGE_MIN} до {AGE_MAX} лет.")
    except ValueError:
        print("Введено не целое число. Попробуйте ещё раз.")


WEIGHT_MIN = 20
WEIGHT_MAX = 350
# Запроси у пользователя его веса (в кг)
while True:
    user_weight_str = input("Введите Ваш вес в килограммах: ")
    user_weight_str_normal = user_weight_str.strip().replace(",", ".")
    try:
        user_weight = float(user_weight_str_normal)
        if WEIGHT_MIN <= user_weight <= WEIGHT_MAX:
            break  # всё ок: число и в диапазоне → выходим из цикла
        else:
            print(f"Вес должен быть от {WEIGHT_MIN} до {WEIGHT_MAX} кг.")
    except ValueError:
        print("Вы ввели не число. Попробуйте ещё раз.")

HEIGHT_MIN = 0.5
HEIGHT_MAX = 2.5
# Запрос у пользователя его роста в метрах
while True:
    user_height_str = input("Введите Ваш рост в метрах: ")
    user_height_str_normal = user_height_str.strip().replace(",", ".")
    try:
        user_height = float(user_height_str_normal)
        if HEIGHT_MIN <= user_height <= HEIGHT_MAX:
            break  # всё ок: число и в диапазоне → выходим из цикла
        else:
            print(f"Рост должен быть от {HEIGHT_MIN} до {HEIGHT_MAX} м.")
    except ValueError:
        print("Вы ввели не число. Попробуйте ещё раз.")


def bmi(user_weight, user_height):
    """Рассчёт индекса массы тела (ИМТ).

    ИМТ = вес (кг) / (рост (м) ** 2).

    Args:
        user_weight: Вес в килограммах (float).
        user_height: Рост в метрах (float).

    Returns:
        float: Значение ИМТ.
    """
    return round((user_weight / (user_height ** 2)), 1)


# коэф. нормы воды в мл для 1 кг веса пользователя
NORM_WATER = 30

# коэф. для перевода в литры
ML_TO_LITR = 1000


def water_needed(user_weight):
    """Рассчитать суточную норму потребления воды по весу.

    Формула: (вес в кг * норма воды в мл/кг) / 1000 → литры.
    Args:
        user_weight (float): Вес человека в килограммах.

    Returns:
        float: Рекомендуемый суточный объём воды в литрах,
        округлённый до 2 знаков.
    """
    return round((user_weight * NORM_WATER) / ML_TO_LITR, 1)


# Пороги и формулировки для возраста 18—25 лет
BMI_AGE_18_25 = [
    (18.5, "недостаточность питания"),
    (19.5, "пониженное питание"),
    (23.0, "нормальное соотношение роста и массы тела"),
    (27.5, "повышенное питание"),
    (30.0, "ожирение I степени"),
    (35.0, "ожирение II степени"),
    (40.0, "ожирение III степени"),
    (float("inf"), "ожирение IV степени"),
]

# Пороги и формулировки для возраста 26—45 лет
BMI_AGE_26_45 = [
    (19.0, "недостаточность питания"),
    (20.0, "пониженное питание"),
    (26.0, "нормальное соотношение роста и массы тела"),
    (28.0, "повышенное питание"),
    (31.0, "ожирение I степени"),
    (36.0, "ожирение II степени"),
    (41.0, "ожирение IV степени"),  # осторожно: см. примечание ниже
    (float("inf"), "ожирение IV степени"),
]


def get_bmi_categories(age: int) -> list:
    """Выбрать таблицу порогов ИМТ в зависимости от возраста.

    Args:
        age: Возраст пользователя в годах.

    Returns:
        list: Соотношения порог/формулировка.
    """
    if 18 <= age <= 25:
        return BMI_AGE_18_25
    return BMI_AGE_26_45


def get_bmi_description(bmi_value, age):
    """
    Возвращает текстовое описание категории состояния по значению ИМТ.

    Параметры:
        bmi_value (float): значение индекса массы тела (ИМТ).
        age (int): возраст пользователя в годах.
    """
    categories = get_bmi_categories(age)
    for threshold, description in categories:
        if bmi_value < threshold:
            return description
    return categories[-1][1]


# вывод итоговый данных пользователя
print(f"Твой возраст : {user_age}.")
bmi_value = bmi(user_weight, user_height)
print(f"Твой ИМТ : {bmi_value}.")
description = get_bmi_description(bmi_value, user_age)
print(f"Оценка по значению ИМТ: {description}.")
water_liters = water_needed(user_weight)
print(f"Твоя норма воды: {water_liters} л.")
print("Расчет окончен. Будь здоров!")
