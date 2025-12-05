import nltk
from nltk.corpus import gutenberg, stopwords
from nltk.probability import FreqDist
import string
import matplotlib.pyplot as plt

try:
    gutenberg.words('austen-sense.txt')
except LookupError:
    nltk.download('book')
try:
    stopwords.words('english')
except LookupError:
    nltk.download('stopwords')

text_name = 'austen-sense.txt'
words = gutenberg.words(text_name)

print(f"Аналіз тексту: {text_name}")

total_words = len(words)
print(f"Кількість слів у тексті (з пунктуацією): {total_words}")
print("-" * 50)

words_lower = [word.lower() for word in words]
fdist_initial = FreqDist(words_lower)
top_10_initial = fdist_initial.most_common(10)

print("Топ-10 слів (з пунктуацією та стоп-словами):")
for word, frequency in top_10_initial:
    print(f"  {word}: {frequency}")

words_initial = [item[0] for item in top_10_initial]
freqs_initial = [item[1] for item in top_10_initial]

plt.figure(figsize=(10, 5))
plt.bar(words_initial, freqs_initial, color='skyblue')
plt.title(f'Топ-10 найбільш вживаних слів у "{text_name}" (Первинний аналіз)')
plt.xlabel('Слово')
plt.ylabel('Частота')
plt.show()

english_stopwords = set(stopwords.words('english'))
punctuations = set(string.punctuation)

def is_valid_word(word):
    return word.isalpha() and word not in english_stopwords and word not in punctuations

filtered_words = [word.lower() for word in words if is_valid_word(word.lower())]

print("-" * 50)
print(f"Текст очищено від стоп-слів та пунктуації.")
print(f"Кількість значущих слів після очищення: {len(filtered_words)}")

fdist_final = FreqDist(filtered_words)
top_10_final = fdist_final.most_common(10)

print("\nТоп-10 найбільш вживаних значущих слів:")
for word, frequency in top_10_final:
    print(f"  {word}: {frequency}")

words_final = [item[0] for item in top_10_final]
freqs_final = [item[1] for item in top_10_final]

plt.figure(figsize=(10, 5))
plt.bar(words_final, freqs_final, color='lightcoral')
plt.title(f'Топ-10 значущих слів у "{text_name}" (Після очищення)')
plt.xlabel('Слово')
plt.ylabel('Частота')
plt.show()