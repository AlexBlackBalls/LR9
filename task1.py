def fill_letters(word, letters):
    ordered = ""
    for i in word.lower():
        if i not in letters:
            letters.add(i)
            ordered += i
    return ordered


word = input("Введите слово: ")
letters = set()
print(fill_letters(word, letters))
print(len(letters))
