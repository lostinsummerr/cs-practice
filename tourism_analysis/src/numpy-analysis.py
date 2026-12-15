import numpy as np
from datetime import datetime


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
