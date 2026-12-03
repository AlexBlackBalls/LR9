def make_set(line):
    result = set()
    for name in line.split(","):
        name = name.strip()
        if name != "":
            result.add(name)
    return result


def course_groups(students, workers):
    everyone = students | workers  # хотя бы в одном списке
    both = students & workers  # и учатся, и работают
    only_students = students - workers  # только учатся
    only_one = students ^ workers  # либо только учатся, либо только работают
    return everyone, both, only_students, only_one


students = make_set(input("Обучающиеся (через запятую): "))
workers = make_set(input("Сотрудники (через запятую): "))
everyone, both, only_students, only_one = course_groups(students, workers)
print("Все люди:", sorted(everyone))
print("И учатся, и работают:", sorted(both))
print("Только учатся:", sorted(only_students))
print("Либо только учатся, либо только работают:", sorted(only_one))
