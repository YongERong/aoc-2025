
def get_input():
    with open("input.txt") as f:
        return f.read()
    
def solution():
    ranges_input = get_input()
    ranges = [range(int(i), int(j)) for i, j in [r.split("-") for r in ranges_input.split(",")]]
    invalid_sum = 0
    for r in ranges:
        for i in r:
            x = str(i)
            n = len(x)
            if n % 2 == 0:
                if x[:n//2] == x[n//2:]:
                    invalid_sum += i
    return invalid_sum




if __name__ == "__main__":
    print(solution())
