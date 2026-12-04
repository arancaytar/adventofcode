from collections import Counter
from sys import stdin

PATTERN = "roygbv"
REV = dict((x,i) for i,x in enumerate(PATTERN))
read_program = lambda x: map(lambda y: REV[y] or 6, x)

def part2(program):
    chars = set(read_program(program))
    gaps = set(range(6)) - chars
    internal_gaps = {x for x in gaps if x > min(chars)}
    print(chars, gaps, internal_gaps)
    return 6 * len(program) - (len(chars) - 1) - len(internal_gaps)


print(part2(input().strip()))
