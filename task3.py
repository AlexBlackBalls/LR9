def make_player(line):
    a, b = line.split()
    return (int(b), a)


def sort_team(team):
    return sorted(team)


team = []
for _ in range(5):
    team.append(make_player(input()))
for height, surname in sort_team(team):
    print(height, "-", surname)
