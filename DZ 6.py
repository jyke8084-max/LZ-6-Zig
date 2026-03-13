text = "Мама мыла раму, а рама мыла маму"

letters = set(text.lower())
print(f"Уникальные буквы: {letters}")

russian_letters = {ch for ch in letters if 'а' <= ch <= 'я'}
print(f"Русские буквы в тексте: {sorted(russian_letters)}")

text1 = "быстрая коричневая лиса"
text2 = "ленивая коричневая собака"
set1 = set(text1.replace(" ", ""))
set2 = set(text2.replace(" ", ""))
common_letters = set1 & set2
print(f"Общие буквы: {common_letters}")
