def add_purchase(line, goods, spent):
    parts = line.split()
    name = parts[0]
    item = " ".join(parts[1:-2])
    qty = int(parts[-2])
    price = int(parts[-1])
    if name not in goods:
        goods[name] = {}
        spent[name] = 0
    goods[name][item] = goods[name].get(item, 0) + qty
    spent[name] += qty * price


goods = {}
spent = {}
print()
line = input()
while line != "":
    add_purchase(line, goods, spent)
    line = input()

for name in goods:
    print(name + ":")
    for item in goods[name]:
        print(item, goods[name][item])
    print("Расходы:", spent[name])
