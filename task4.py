PUNCT = ".,!?;:-—()«»\"'"


def count_words(text, counts):
    for word in text.lower().split():
        word = word.strip(PUNCT)
        if word != "":
            counts[word] = counts.get(word, 0) + 1


def longest_words(counts):
    max_len = max(len(w) for w in counts)
    return sorted(w for w in counts if len(w) == max_len)


def most_frequent_words(counts):
    top = max(counts.values())
    return sorted(w for w in counts if counts[w] == top)


def rarest_words(counts):
    low = min(counts.values())
    return sorted(w for w in counts if counts[w] == low)


def words_by_frequency(counts):
    return sorted(counts, key=lambda w: (-counts[w], w))


text = input("Введите текст: ")
counts = {}
count_words(text, counts)
if counts:
    print("Различных слов:", len(counts))
    print("Самое длинное:", ", ".join(longest_words(counts)))
    print("Самое частотное:", ", ".join(most_frequent_words(counts)))
    print("Самое редкое:", ", ".join(rarest_words(counts)))
    print("Слова по частоте:")
    for w in words_by_frequency(counts):
        print(w, counts[w])
