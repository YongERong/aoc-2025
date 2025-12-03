def get_input():
	with open("testcase.txt") as f:
		for line in f:
			yield line

def solution():
	curr = 50
	score = 0
	for l in get_input():
		direction = -1 if l[0] == "L" else 1
		n = int(l[1:])
		print("\n","score", score)
		print(l.strip())
		print(curr)
		curr += (n * direction)
		if curr == 0 and n > 0:
			score += 1
		while curr < 0:
			if curr != 0:
				score += 1
			curr += 100
		while curr > 99:
			if curr != 0:
				score += 1
			curr -= 100
	return score

def main():
	print(solution())

if __name__ == "__main__":
	main() 
