import numpy as np
from load_data import load_csv, get_month_name, get_month_number
from datetime import datetime


def count_rows(data):
    """Считает количество строк."""
    return len(data)


def calculate_total_price(data):
    """Считает общую сумму всех туров."""
    return sum(tour['price'] for tour in data)


def find_most_popular_destination(data):
    """Находит направление с самой большой суммой продаж."""
    destination_totals = {}
    for tour in data:
        dest = tour['destination']
        destination_totals[dest] = destination_totals.get(dest, 0) + tour['price']
    
    most_popular = max(destination_totals, key=destination_totals.get)
    return most_popular, destination_totals[most_popular]


def calculate_monthly_totals(data):
    """Считает сумму продаж по месяцам."""
    monthly_totals = {}
    for tour in data:
        month = get_month_number(tour['date'])
        month_name = get_month_name(tour['date'])
        monthly_totals[month_name] = monthly_totals.get(month_name, 0) + tour['price']
    
    # Сортируем по номеру месяца
    sorted_totals = {}
    for i in range(1, 13):
        month_name = get_month_name(datetime(2024, i, 1))
        if month_name in monthly_totals:
            sorted_totals[month_name] = monthly_totals[month_name]
    
    return sorted_totals


def compare_destinations(data, dest1, dest2):
    """Сравнивает два направления по средней цене."""
    prices1 = [tour['price'] for tour in data if tour['destination'] == dest1]
    prices2 = [tour['price'] for tour in data if tour['destination'] == dest2]
    
    avg1 = sum(prices1) / len(prices1) if prices1 else 0
    avg2 = sum(prices2) / len(prices2) if prices2 else 0
    
    return avg1, avg2


def calculate_price_per_night(data):
    """Считает среднюю цену за ночь (наш собственный расчёт)."""
    prices_per_night = [tour['price'] / tour['nights'] for tour in data]
    return sum(prices_per_night) / len(prices_per_night)


def numpy_analysis(data):
    """Анализ данных с использованием NumPy."""
    # Массив цен
    prices = np.array([tour['price'] for tour in data])
    print("\n=== NumPy анализ ===")
    print(f"Форма массива цен: {prices.shape}")
    print(f"Средняя цена: {prices.mean():,.0f} руб.")
    print(f"Максимальная цена: {prices.max():,.0f} руб.")
    
    # Значения выше среднего
    above_average = prices[prices > prices.mean()]
    print(f"Количество туров выше средней цены: {len(above_average)}")
    
    # Таблица: цена и количество ночей
    table = np.array([[tour['price'], tour['nights']] for tour in data])
    print(f"\nФорма таблицы (цена, ночи): {table.shape}")
    print(f"Первые 3 строки:\n{table[:3, :2]}")
    
    return prices, table


def main():
    # Загрузка данных - ВАЖНО: путь ../data/tours.csv
    data = load_csv('../data/tours.csv')
    
    # Расчёты
    total_rows = count_rows(data)
    total_price = calculate_total_price(data)
    most_popular_dest, dest_total = find_most_popular_destination(data)
    monthly_totals = calculate_monthly_totals(data)
    avg_turkey, avg_egypt = compare_destinations(data, 'Турция', 'Египет')
    avg_price_per_night = calculate_price_per_night(data)
    
    # Вывод результатов
    print(f"Строк в файле: {total_rows}")
    print(f"Общая стоимость туров: {total_price:,.0f} руб.")
    print(f"Самое популярное направление: {most_popular_dest} ({dest_total:,.0f} руб.)")
    print(f"Стоимость туров в январе: {monthly_totals.get('Январь', 0):,.0f} руб.")
    print(f"Средняя цена тура в Турции: {avg_turkey:,.0f} руб.")
    print(f"Средняя цена за ночь: {avg_price_per_night:,.0f} руб.")
    
    # NumPy анализ
    numpy_analysis(data)
    
    # Запись в файл - ВАЖНО: путь ../results/answers.txt
    with open('../results/answers.txt', 'w', encoding='utf-8') as f:
        f.write(f"Строк в файле: {total_rows}\n")
        f.write(f"Общая стоимость туров: {total_price:,.0f} руб.\n")
        f.write(f"Самое популярное направление: {most_popular_dest} ({dest_total:,.0f} руб.)\n")
        f.write(f"Стоимость туров в январе: {monthly_totals.get('Январь', 0):,.0f} руб.\n")
        f.write(f"Средняя цена тура в Турции: {avg_turkey:,.0f} руб.\n")
        f.write(f"Средняя цена за ночь: {avg_price_per_night:,.0f} руб.\n")
    
    print("\nРезультаты сохранены в results/answers.txt")


if __name__ == '__main__':
    main()
