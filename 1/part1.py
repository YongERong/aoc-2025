def get_input():
	with open("input.txt") as f:
		for line in f:
			yield line

def solution():
	curr = 50
	score = 0
	for l in get_input():
		direction = -1 if l[0] == "L" else 1
		n = int(l[1:])
		curr += (n * direction)
		while curr < 0:
			curr += 100
		while curr > 99:
			curr -= 100
		if curr == 0:
			score += 1
	return score

def main():
	print(solution())

if __name__ == "__main__":
	main() 
