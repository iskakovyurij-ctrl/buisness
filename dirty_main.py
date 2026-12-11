# dirty_main.py
from datetime import datetime

# Импорт всех функций с помощью конструкции *
from application.salary import *
from application.db.people import *

if __name__ == '__main__':
    print(f"Текущая дата и время: {datetime.now().strftime('%d.%m.%Y %H:%M:%S')}\n")

    calculate_salary()
    get_employees()
