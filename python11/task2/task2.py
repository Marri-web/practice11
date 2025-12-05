import pandas as pd
import matplotlib.pyplot as plt

try:
    df = pd.read_csv('data.csv',
                     sep=',',
                     encoding='latin1',
                     parse_dates=True,
                     index_col='Date')
except FileNotFoundError:
    print("Помилка: Файл 'data.csv' не знайдено.")
    exit()
except Exception as e:
    print(f"Критична помилка при читанні CSV-файлу: {e}")
    print("Спробуйте відкрити файл 'data.csv' у текстовому редакторі та перевірити розділювач.")
    exit()

df.index = pd.to_datetime(df.index, format='%d/%m/%Y')

df_2011 = df[df.index.year == 2011]

print("📊 Базовий огляд DataFrame за 2011 рік:")
print("\n--- df_2011.head() ---")
print(df_2011.head())
print("\n--- df_2011.info() ---")
df_2011.info()
print("\n--- df_2011.describe() ---")
print(df_2011.describe())
print("-" * 50)

total_riders_all = df_2011.select_dtypes(include=['int64', 'float64']).sum().sum()
print(f"Загальна кількість велосипедистів за весь 2011 рік: {int(total_riders_all)}")
print("-" * 50)

riders_by_station = df_2011.select_dtypes(include=['int64', 'float64']).sum().sort_values(ascending=False)
print("Загальна кількість велосипедистів за 2011 рік на кожній велодоріжці:")
print(riders_by_station)
print("-" * 50)

top_3_stations = riders_by_station.head(3).index.tolist()
print(f"Аналізуємо три найбільш популярні велодоріжки: {', '.join(top_3_stations)}")

monthly_riders = df_2011[top_3_stations].groupby(df_2011.index.month).sum()

print("\nМаксимальна кількість поїздок за місяць для кожної з ТОП-3 доріжок:")
for station in top_3_stations:
    most_popular_month_num = monthly_riders[station].idxmax()
    max_riders = monthly_riders[station].max()
    print(f"   * {station}: Місяць №{int(most_popular_month_num)} ({max_riders} поїздок)")
print("-" * 50)

# ПОБУДОВА ГРАФІКА
target_station = top_3_stations[0]
print(f"Побудова графіка завантаженості для ТОП-3 велодоріжок...")

plt.style.use('ggplot')
monthly_riders.plot(figsize=(15, 6))

plt.title(f'Завантаженість ТОП-3 велодоріжок за місяцями у 2011 році')
plt.xlabel('Місяць')
plt.ylabel('Кількість велосипедистів')
plt.xticks(ticks=monthly_riders.index, labels=['Січ', 'Лют', 'Бер', 'Кві', 'Тра', 'Чер', 'Лип', 'Сер', 'Вер', 'Жов', 'Лис', 'Гру'])
plt.grid(True)
plt.legend(title='Велодоріжка')

plt.show()