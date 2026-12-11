# application/salary.py
from datetime import datetime


def calculate_salary() -> None:
    """Заглушка для расчёта зарплаты."""
    current_date = datetime.now().strftime("%d.%m.%Y %H:%M:%S")
    print(f"[{current_date}] Функция calculate_salary() вызвана. Расчёт зарплаты выполнен.")
