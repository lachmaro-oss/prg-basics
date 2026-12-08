###
with open('countries.txt', 'r') as file:
    num = 1
    for line in file:
        print(f"{num}. {line}", end="")
        num += 1
        