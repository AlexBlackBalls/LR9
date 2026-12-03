def same_letters(line):
    words = line.lower().split()
    set1 = set(words[0])
    set2 = set(words[1])
    set3 = set(words[2])
    return set1 == set2 and set2 == set3


print(same_letters(input()))
