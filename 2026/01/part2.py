from sys import stdin
from collections import Counter
from math import prod

print(prod(next(zip(*Counter(map(int, stdin.read().split())).most_common()[-3:]))))
