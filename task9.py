# Задача 9*. Книги на лето (словарь)

def add_book(line, books):
    """Строка 'Автор Название: 4' -> books['Автор Название'] = 4."""
    title, count = line.rsplit(':', 1)
    books[title.strip()] = int(count)


def total_books(books):
    """9.2. Общее количество книг."""
    return sum(books.values())


def can_give(books, n, k):
    """9.3. Можно ли выдать n детям по k РАЗНЫХ книг.
    Одну книгу получат не больше min(копий, n) детей,
    поэтому сумма таких min должна быть не меньше n * k."""
    available = 0
    for count in books.values():
        available += min(count, n)
    return available >= n * k


def make_sets(books, n, k):
    """9.4. Наборы книг для каждого ребенка (жадно: берем книги,
    которых осталось больше всего). Вызывать, если can_give вернула True."""
    left = dict(books)  # копия, чтобы не испортить исходный словарь
    result = []
    for _ in range(n):
        order = sorted(left, key=lambda t: (-left[t], t))
        chosen = order[:k]
        for title in chosen:
            left[title] -= 1
        result.append(sorted(chosen))
    return result


books = {}
print('Введите книги (закончите пустой строкой):')
line = input()
while line != '':
    add_book(line, books)
    line = input()
n = int(input('N: '))
k = int(input('K: '))

# 9.1
for title in sorted(books):
    print(title + ':', books[title])
# 9.2
print('Всего книг:', total_books(books))
# 9.3 и 9.4
if can_give(books, n, k):
    print('Возможно выдать книги')
    print('Вариант комплектования:')
    for number, kit in enumerate(make_sets(books, n, k), 1):
        print(number)
        for title in kit:
            print(title)
else:
    print('Книг не хватит')
