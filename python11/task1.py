import pandas as pd

countries = {
   "Ukraine": [603.7, 41.1, "Europe"],
   "China": [9597.0, 1412.0, "Asia"],
   "Canada": [9985.0, 38.0, "North America"],
   "Brazil": [8516.0, 214.0, "South America"],
   "Nigeria": [923.8, 218.0, "Africa"],
   "India": [3287.0, 1408.0, "Asia"],
   "Egypt": [1010.0, 109.0, "Africa"],
   "Germany": [357.6, 83.2, "Europe"],
   "Australia": [7692.0, 26.0, "Australia/Oceania"],
   "Mexico": [1964.0, 129.0, "North America"]
}

df = pd.DataFrame.from_dict(countries, orient='index',
                            columns=['area_thousand_km2','population_million','continent'])
df.index.name = 'country'
df = df.reset_index()

df['population_total'] = (df['population_million'] * 1_000_000).astype(int)
df['pop_per_km2'] = (df['population_total'] / (df['area_thousand_km2'] * 1000)).round(2)

print("\n--- Словник (оригінал) ---")
for k, v in countries.items():
    print(f"{k}: {v}")
print("\n--- DataFrame: перші 3 рядки ---")
print(df.head(3))

print("\n--- Типи даних ---")
print(df.dtypes)
print("\n--- Форма (рядки, стовпці) ---")
print(df.shape)
print("\n--- Описова статистика ---")
print(df.describe())

print("\n--- Країни з населенням > 100 млн ---")
print(df[df['population_million'] > 100][['country','population_million']])

print("\n--- Сортування за спаданням population_million ---")
print(df.sort_values('population_million', ascending=False)[['country','population_million']])

print("\n--- Середнє по континентах ---")
print(df.groupby('continent').mean(numeric_only=True).round(2))

print("\n--- Максимальне population_million по континентах ---")
print(df.groupby('continent')['population_million'].max())

print("\n--- Кількість унікальних країн ---")
print("Всього:", df['country'].nunique())
print(df.groupby('continent')['country'].nunique())
