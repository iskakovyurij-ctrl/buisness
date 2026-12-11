# main.py
from datetime import datetime

# Импортируем функции из наших модулей
from application.salary import calculate_salary
from application.db.people import get_employees

if __name__ == '__main__':
    print(f"Текущая дата и время: {datetime.now().strftime('%d.%m.%Y %H:%M:%S')}\n")

    calculate_salary()
    get_employees()
