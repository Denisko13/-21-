def format_price(price):                     # Створюємо функцію для форматування ціни
    return f"{price:.2f} грн"                # Повертаємо число з 2 знаками після коми і "грн"

def check_availability(store, *items):       # Перевіряємо наявність товарів; *items — список товарів
    return {item: store.get(item, [0, False]) for item in items}
                                             # Повертаємо словник: якщо товару нема — [0, False]

def make_order(store):                       # Функція оформлення замовлення
    products = input("Введіть товари через пробіл: ").split()
                                             # Користувач вводить товари, split() робить список

    selected = check_availability(store, *products)
                                             # Перевіряємо кожен введений товар

    unavailable = [name for name, data in selected.items() if not data[1]]
                                             # Список товарів, яких немає в наявності

    if unavailable:                          # Якщо є відсутні товари
        print("Немає в наявності:", ", ".join(unavailable))
                                             # Виводимо їх
        return                               # Зупиняємо оформлення

    total = 0                                # Змінна для загальної суми
    print("\nВаше замовлення:")              # Заголовок

    for name, (price, _) in selected.items():
                                             # Перебираємо всі вибрані товари
        print(f"{name}: {format_price(price)}")
                                             # Виводимо назву та ціну
        total += price                       # Додаємо ціну до загальної суми

    print("Сума до сплати:", format_price(total))
                                             # Виводимо остаточну суму

def show_products(store):                    # Функція показу списку товарів
    print("\nСписок товарів:")               # Заголовок

    for name, (price, available) in store.items():
                                             # Перебираємо всі товари магазину
        status = "є в наявності" if available else "немає в наявності"
                                             # Встановлюємо статус текстом
        print(f"{name}: {format_price(price)} ({status})")
                                             # Виводимо товар, ціну і статус

def main():                                  # Головна функція програми
    store = {                                # Словник товарів
        "Хліб": [25, True],                  # Ціна 25, є
        "Молоко": [36, True],                # Ціна 36, є
        "Сир": [120, False],                 # Немає в наявності
        "Яблука": [48, True],                # Є
        "Йогурт": [30, False]                # Немає
    }

    while True:                              # Нескінченне меню
        print("\n1 - Переглянути товари")    # Опція 1
        print("2 - Зробити замовлення")      # Опція 2

        choice = input("Ваш вибір: ")        # Вводимо вибір

        if choice == "1":                    # Якщо вибрано 1
            show_products(store)             # Показуємо всі товари

        elif choice == "2":                  # Якщо вибрано 2
            make_order(store)                # Робимо замовлення
            print("Дякуємо за покупку!")     # Повідомлення
            break                            # Вихід з циклу

        else:                                # Якщо помилковий вибір
            print("Невірна опція, спробуйте ще раз.")
                                             # Повідомлення про помилку

if __name__ == "__main__":                  # Якщо файл запускається напряму
    main()                                   # Запуск головної функції