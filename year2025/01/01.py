from pathlib import Path

filename = Path(__file__).with_suffix(".txt")

list_of_lines = []

with open(filename) as file:
	for line in file:
		list_of_lines.append(line.rstrip())

counter = 50
count_zeros = 0

for line in list_of_lines:
	direction = line[:1]
	steps = int(line[1:])

	if direction == "L":
		counter -= steps
	elif direction == "R":
		counter += steps

	counter %= 100

	if counter == 0:
		count_zeros += 1


print(count_zeros)
