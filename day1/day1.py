
n = {}

with open("input.txt", "r") as f:
	for line in f:
		if line in n.keys():
			n[line] += 1
		else:
			n[line] = 1

	# part 1
	desc = sorted(n.items(), key=lambda x: x[1], reverse=True)
	print(int(desc[0][0]) * int(desc[1][0]) * int(desc[2][0]))

	# part 2
	desc = sorted(n.items(), key=lambda x: x[1])
	print(int(desc[0][0]) * int(desc[1][0]) * int(desc[2][0]))
