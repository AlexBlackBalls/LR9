def add_region(line, city_to_region):
    region, cities = line.split(":", 1)
    for city in cities.split(","):
        city = city.strip()
        if city != "":
            city_to_region[city] = region.strip()


city_to_region = {}
print("Области:")
line = input()
while line != "":
    add_region(line, city_to_region)
    line = input()

print("Города:")
queries = []
city = input()
while city != "":
    queries.append(city.strip())
    city = input()

print()
for city in queries:
    print(city_to_region.get(city, "Город не найден"))
