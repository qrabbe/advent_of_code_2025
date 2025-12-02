from pathlib import Path

filename = Path(__file__).with_suffix(".txt")


with open(filename) as file:
	items = file.read().split(",")

counter = 0
for el in items:
	bounderies = el.split("-")

	for i in range(int(bounderies[0]), int(bounderies[1]) + 1):
		s = str(i)
		if len(s) % 2 == 0:
			mid = len(s) // 2
			left = s[:mid]
			right = s[mid:]
			if left == right:
				counter += i

print(counter)
