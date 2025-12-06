from pathlib import Path


filename = Path(__file__).with_suffix(".txt")

nums = []
ops = []
with open(filename) as file:
	lines = file.read().splitlines()
	for line in lines:
		if "+" in line or "*" in line:
			ops = line.lstrip().split()
		else:
			parts = line.lstrip().split()
			nums.append(parts)


total = 0
for i in range(len(ops)):
	if ops[i] == "+":
		sub = 0
		for j in range(len(nums)):
			sub += int(nums[j][i])
	if ops[i] == "*":
		sub = 1
		for j in range(len(nums)):
			sub *= int(nums[j][i])
	total += sub

print(total)
