import csv
from datetime import datetime


def load_csv(filepath):
    """Читает CSV-файл и возвращает список словарей."""
    data = []
    with open(filepath, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Преобразуем числовые поля
            row['id'] = int(row['id'])
            row['price'] = float(row['price'])
            row['nights'] = int(row['nights'])
            row['travelers'] = int(row['travelers'])
            row['date'] = datetime.strptime(row['date'], '%Y-%m-%d')
            data.append(row)
    return data


def get_month_name(date):
    """Возвращает название месяца на русском."""
    months = [
        'Январь', 'Февраль', 'Март', 'Апрель', 'Май', 'Июнь',
        'Июль', 'Август', 'Сентябрь', 'Октябрь', 'Ноябрь', 'Декабрь'
    ]
    return months[date.month - 1]


def get_month_number(date):
    """Возвращает номер месяца."""
    return date.month
