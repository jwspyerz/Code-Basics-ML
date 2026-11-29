with open("numbers.txt", "w") as f:
    for nums in range(1,6):
        f.write(f"{nums}\n")
with open("numbers.txt") as f:
    numbers = f.read()
    print(numbers)
with open("numbers.txt") as f:
    total = 0
    for line in f:
        total += int(line)
    print(total)
