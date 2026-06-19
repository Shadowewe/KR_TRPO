import json
import os
import datetime

FILE_NAME = 'weather.json'

def load_data():
    """Загружает данные из JSON-файла."""
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def save_data(data):
    """Сохраняет данные в JSON-файл."""
    with open(FILE_NAME, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

datas = load_data()

def add_record():
    new_t = float(input('Введите температуру: '))
    new_d = input('Введите описание погоды: ')

    if new_t:
        today = datetime.date.today().strftime('%Y-%m-%d')
        datas.append({
            'date': today,
            'temperature': new_t,
            'description': new_d
        })
        save_data(datas)
    pass

def show_all():
    """Выводит все записи."""
    data = load_data()
    for i in datas:
        print(f"{i['date']} | {i['temperature']} | {i['description']}")
    # TODO: вывести все записи в формате: Дата | Температура | Описание
    pass

def show_last_week():
    """Выводит записи за последние 7 дней."""
    data = load_data()
    for i in data:
        if (datetime.date.today() - datetime.date.fromisoformat(i['date'])).days <= 7:
            print(f"{i['date']} | {i['temperature']} | {i['description']}")
    pass

def show_menu():
    """Показывает меню и обрабатывает выбор пользователя."""
    while True:
        print("\n=== Дневник погоды ===")
        print("1. Добавить запись")
        print("2. Показать все записи")
        print("3. Показать записи за неделю")
        print("0. Выход")
        
        choice = input("Выберите действие: ")
        
        if choice == '1':
            add_record()
        elif choice == '2':
            show_all()
        elif choice == '3':
            show_last_week()
        elif choice == '0':
            print("До свидания!")
            break
        else:
            print("Неверный выбор!")

if __name__ == '__main__':
    show_menu()