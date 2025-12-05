from pathlib import Path

filename = Path(__file__).with_suffix(".txt")

range_list = []
with open(filename) as file:
	lines = file.read().splitlines()

	for line in lines:
		if line.strip() == "":
			break
		parts = line.split("-")
		range_list.append((int(parts[0]), int(parts[1])))
