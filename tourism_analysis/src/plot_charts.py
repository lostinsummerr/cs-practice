import matplotlib.pyplot as plt
from load_data import load_csv, get_month_name, get_month_number
from datetime import datetime


def plot_monthly_trend(data):
    """Линейный график: стоимость туров по месяцам."""
    monthly_totals = {}
    for tour in data:
        month_name = get_month_name(tour['date'])
        monthly_totals[month_name] = monthly_totals.get(month_name, 0) + tour['price']
    
    # Сортируем по месяцам
    months = []
    values = []
    for i in range(1, 13):
        month_name = get_month_name(datetime(2024, i, 1))
        if month_name in monthly_totals:
            months.append(month_name)
            values.append(monthly_totals[month_name])
    
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(months, values, marker='o', linewidth=2, markersize=8)
    ax.set_title("Стоимость туров по месяцам", fontsize=14, fontweight='bold')
    ax.set_xlabel("Месяц", fontsize=12)
    ax.set_ylabel("Стоимость, руб.", fontsize=12)
    ax.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    fig.savefig("../charts/by_month.png", dpi=160, bbox_inches="tight")
    plt.close()
    print("Сохранён график: charts/by_month.png")


def plot_by_destination(data):
    """Столбчатая диаграмма: стоимость по направлениям."""
    destination_totals = {}
    for tour in data:
        dest = tour['destination']
        destination_totals[dest] = destination_totals.get(dest, 0) + tour['price']
    
    destinations = list(destination_totals.keys())
    values = list(destination_totals.values())
    
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar(destinations, values, color='steelblue')
    ax.set_title("Стоимость туров по направлениям", fontsize=14, fontweight='bold')
    ax.set_xlabel("Направление", fontsize=12)
    ax.set_ylabel("Стоимость, руб.", fontsize=12)
    ax.set_ylim(0, max(values) * 1.1)
    plt.xticks(rotation=45)
    fig.savefig("../charts/by_destination.png", dpi=160, bbox_inches="tight")
    plt.close()
    print("Сохранён график: charts/by_destination.png")


def plot_price_distribution(data):
    """Гистограмма: распределение цен."""
    prices = [tour['price'] for tour in data]
    
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.hist(prices, bins=20, color='coral', edgecolor='black', alpha=0.7)
    ax.set_title("Распределение цен туров", fontsize=14, fontweight='bold')
    ax.set_xlabel("Цена, руб.", fontsize=12)
    ax.set_ylabel("Количество туров", fontsize=12)
    ax.grid(True, alpha=0.3, axis='y')
    fig.savefig("../charts/price_distribution.png", dpi=160, bbox_inches="tight")
    plt.close()
    print("Сохранён график: charts/price_distribution.png")


def plot_price_vs_nights(data):
    """Scatter plot: цена vs количество ночей."""
    prices = [tour['price'] for tour in data]
    nights = [tour['nights'] for tour in data]
    
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(nights, prices, alpha=0.6, s=50, color='green')
    ax.set_title("Зависимость цены от количества ночей", fontsize=14, fontweight='bold')
    ax.set_xlabel("Количество ночей", fontsize=12)
    ax.set_ylabel("Цена, руб.", fontsize=12)
    ax.grid(True, alpha=0.3)
    fig.savefig("../charts/price_vs_nights.png", dpi=160, bbox_inches="tight")
    plt.close()
    print("Сохранён график: charts/price_vs_nights.png")


def main():
    data = load_csv('../data/tours.csv')
    
    plot_monthly_trend(data)
    plot_by_destination(data)
    plot_price_distribution(data)
    plot_price_vs_nights(data)
    
    print("\nВсе графики сохранены в папке charts/")


if __name__ == '__main__':
    main()
