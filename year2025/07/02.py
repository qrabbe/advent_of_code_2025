from pathlib import Path

filename = Path(__file__).with_suffix(".txt")

universes = []

with open(filename) as file:
	_lines = file.read().splitlines()

universes.append((0, 0, _lines))

done_universes = []

while universes != []:
	starty, startx, lines = universes[0]

	for y in range(starty, len(lines)):
		_startx = startx if y == starty else 0
		for x in range(_startx, len(lines[y])):
			prev = lines[y - 1][x]
			char = lines[y][x]
			if char == ".":
				if prev == "S" or prev == "|":
					lines[y] = lines[y][:x] + "|" + lines[y][x + 1 :]
			if char == "^":
				if prev == "S" or prev == "|":
					new_line = lines[y][:x] + "_" + lines[y][x + 1 :]
					lines[y] = new_line
					_lines_before = lines[:y]
					_line_left = lines[y][: x - 1] + "|" + lines[y][x + 1 - 1 :]
					_line_right = lines[y][: x + 1] + "|" + lines[y][x + 1 + 1 :]
					_lines_after = lines[y + 1 :]
					universes.append(
						(y, x, _lines_before + [_line_left] + _lines_after)
					)  # left
					universes.append(
						(y, x, _lines_before + [_line_right] + _lines_after)
					)  # right

	done_universes.append(universes[0])
	universes = universes[1:]


count = 0
for universie in done_universes:
	if "|" in universie[2][-1]:
		count += 1

print(count)
