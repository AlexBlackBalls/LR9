def count_letters(text, counts):
    for ch in text.lower():
        if ch != " ":
            counts[ch] = counts.get(ch, 0) + 1


def is_anagram(s1, s2):
    d1 = {}
    d2 = {}
    count_letters(s1, d1)
    count_letters(s2, d2)
    return d1 == d2


first = input()
second = input()
print(is_anagram(first, second))
