from pathlib import Path

filename = Path(__file__).with_suffix(".txt")

range_list = []
id_list = []
with open(filename) as file:
	lines = file.read().splitlines()

	is_range = True
	for line in lines:
		if line == "":
			is_range = False
			continue
		if is_range:
			parts = line.split("-")
			range_list.append((int(parts[0]), int(parts[1])))
		else:
			id_list.append(int(line))


total = 0
for id in id_list:
	for r in range_list:
		if id >= r[0] and id <= r[1]:
			total += 1
			break

print(total)
