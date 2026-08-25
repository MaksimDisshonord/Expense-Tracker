import json
import random

# Открываем файл data.json для чтения ("r" = read)
# with автоматически закроет файл после завершения блока
with open("data.json", "r") as file:
# Читаем JSON из файла и превращаем его в Python-словарь
    data = json.load(file)


def add_expense():
    name = input("Введите название: ")
    amount = int(input("Введите сумму: "))
    category = input("Введите категорию: ")

    expense = {
        "id": random.randint(50, 750),
        "name": name,
        "amount": amount,
        "category": category
    }
    data.append(expense)

def show_expenses():
    print(data)


def delete_expense():
    user_id = int(input("Введите id: "))
    for expence in data:
        if expence["id"] == user_id:
            data.remove(expence)



def show_statistics():
    total = 0
    for expence in data:
        print(expence["name"], expence["amount"])
        total += expence["amount"]
    print(f"Итог : {total}")



while True:
    # Получаем данные
    user = input("""
            ==== Expense Tracker ====

            1. Добавить расход
            2. Показать расходы
            3. Удалить расход
            4. Подсчет расходов
            5. Выход
            
               """)

    if user == "1":
        add_expense()
    elif user == "2":
        show_expenses()
    elif user == "3":
        delete_expense()
    elif user == "4":
        show_statistics()
    elif user == "5":
        break
        # Выход

# Открываем файл для записи ("w" = write)
# ВАЖНО: режим "w" перезаписывает файл целиком
with open("data.json", "w") as file:
    # Сохраняем Python-словарь в JSON-файл
    json.dump(data, file, indent=4)