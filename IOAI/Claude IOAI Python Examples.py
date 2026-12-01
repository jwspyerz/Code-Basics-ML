with open("notes.txt", "w") as f:
    f.write("hello\n")
    f.write("world\n")

with open("notes.txt") as f:
    text = f.read()          # whole file as one string
print(text)

with open("notes.txt") as f:
    for line in f:           # one line at a time
        print(line)  # strip() removes the trailing \n


xs = [10, 20, 30, 40, 50]
print(xs[1:4])
print(xs[-2:])
print(xs[::-1])
print(xs[::2])