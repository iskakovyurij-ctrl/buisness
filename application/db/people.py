# application/db/people.py
from datetime import datetime


def get_employees() -> None:
    """Заглушка для получения списка сотрудников."""
    current_date = datetime.now().strftime("%d.%m.%Y %H:%M:%S")
    print(f"[{current_date}] Функция get_employees() вызвана. Список сотрудников получен.")
