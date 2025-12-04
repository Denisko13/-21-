import requests                    # Щоб отримувати дані з сайтів (наприклад, з Google, YouTube, API)
import numpy as np                 # Для математики: числа, масиви, обчислення
import pandas as pd                # Для таблиць: як Excel, але в Python
import datetime                    # Щоб працювати з датою і часом
import pyttsx3                     # Щоб озвучити текст голосом (працює без інтернету)

#1 Requests – отримання даних з вебу
try:
    response = requests.get("https://api.github.com")   # надсилаємо запит до сайту GitHub
    print("Requests : Статус відповіді =", response.status_code)  # 200 = сайт відповів нормально
except Exception as e:                                      # якщо немає інтернету або помилка
    print("Помилка у requests:", e)                         # виводимо, що саме пішло не так

#2 NumPy – обчислення середнього значення
try:
    arr = np.array([5, 10, 15, 20])                    # створюємо масив із чотирьох чисел
    print("NumPy : Середнє значення =", np.mean(arr))       # швидко рахуємо середнє (12.5)
except Exception as e:
    print("Помилка у NumPy:", e)                            # на випадок, якщо numpy не встановлено

#3 Pandas – створення таблиці (DataFrame)
try:
    data = {'Імʼя': ['Денис', 'Міра', 'Максим'],              # словник із двома стовпцями
            'Оцінка': [90, 85, 95]}
    df = pd.DataFrame(data)                                 # перетворюємо словник у красиву таблицю
    print("Pandas :\n", df)                                # виводимо таблицю на екран
except Exception as e:
    print("Помилка у Pandas:", e)

#4 Datetime – поточний час
try:
    now = datetime.datetime.now()                          # беремо поточну дату і час
    formatted_time = now.strftime("%Y-%m-%d %H:%M:%S")      # форматуємо як 2025-12-01 14:30:25
    print("Datetime: Поточна дата та час =", formatted_time)
except Exception as e:
    print("Помилка у datetime:", e)

#5 pyttsx3 – озвучення тексту
try:
    engine = pyttsx3.init()                                # запускаємо голосовий движок
    engine.say("Hello Taras Anatoliyovich.")               # ставимо в чергу цей текст
    engine.runAndWait()                                    # чекаємо, поки комп’ютер проговорить
    print("pyttsx3 : текст озвучено")
except Exception as e:                                      # якщо голос не встановлено (Linux/Mac)
    print("Помилка у pyttsx3:", e)