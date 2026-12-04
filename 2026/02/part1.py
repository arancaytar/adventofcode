from numpy import diff
from sys import stdin

PATTERN = "roygbv"
REV = dict((x,i) for i,x in enumerate(PATTERN))
read_program = lambda x: map(lambda y: REV[y] or 6, x)

def part1(program):
    p = (diff([0] + list(read_program(program))) + 6) % 6
    return sum((x or 6) for x in p)


print(part1(input().strip()))
