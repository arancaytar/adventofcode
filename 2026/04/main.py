from sys import stdin

def align(s):
    cycles = 0
    s = list(s)
    n = len(s)    
    for length in range(1, n):
        pattern = s[:length]
        for i,c in enumerate(s[length:]):
            cycles += 1
            if c != pattern[i%length] and c != '?':
                if pattern[i%length] != '?':
                    break
                pattern[i%length] = c
        else:
            print(cycles)
            return length
    print(cycles)
    return n
     
def part1(data):
    return sum(map(align, data.split()))

def part2(data):
    return align("".join(data.split()))

def main():
    data = stdin.read().strip()
    print(part1(data))
    print(part2(data))

main()