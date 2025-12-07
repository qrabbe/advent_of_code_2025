from pathlib import Path

filename = Path(__file__).with_suffix(".txt")
with open(filename) as file:
	lines = file.read().splitlines()
count = 0
for y in range(1, len(lines)):
	for x in range(0, len(lines[y])):
		prev = lines[y - 1][x]
		char = lines[y][x]
		if char == ".":
			if prev == "S" or prev == "|":
				lines[y] = lines[y][:x] + "|" + lines[y][x + 1 :]
		if char == "^":
			if prev == "S" or prev == "|":
				lines[y] = lines[y][: x - 1] + "|" + lines[y][x + 1 - 1 :]  # left
				lines[y] = lines[y][: x + 1] + "|" + lines[y][x + 1 + 1 :]  # right
				count += 1
print(count)
