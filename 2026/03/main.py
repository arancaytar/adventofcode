from grid import Grid
from sys import stdin
import numpy as np
from bisect import bisect_left

def part1(g):
    count = 0
    for y1,row in enumerate(g.grid.transpose()):
        sparse = np.flatnonzero(row)
        for i in range(len(sparse)):
            x1 = sparse[i]
            for j in range(i+1, len(sparse)):
                x2 = sparse[j]
                y2 = (x2 - x1) + y1
                if y2 >= g.height:
                    break
#                if g[y2,x1] and g[y2,x2]:
#                    print(x1,y1,x2,y2)
                count += g[x1,y2] and g[x2,y2]
    return count

def part2(g):
    sparse = [np.flatnonzero(row) for row in g.grid.transpose()]
    count = 0
    for y1,row1 in enumerate(sparse):
        for i in range(len(row1)):
            # First point (x1,y1) is the top-most point.
            x1 = row1[i]

            # Second point on the same row (non-rotated square).
            for j in range(i+1, len(row1)):
                x2 = row1[j]
                y2 = (x2 - x1) + y1
                if y2 >= g.height:
                    break
                count += g[x1,y2] and g[x2,y2]

            # Second point (x2,y2) below and to the left of (x1,y1).
            # The third point will be at x3 = (x1 + y2-y1) < g.width, so y2 < g.width-x1+y1.
            # (y2>y1, so x3 > x1 >= 0 is free).
            # The third point is also at y3 = (y1 + x1-x2) < g.height, so x2 > x1 + y1 - g.height
            # (x1>x2, so y3 > y1 >= 0 is also free).

            min_x2 = x1 + y1 - g.height
            for y2 in range(y1+1, min(g.height, g.width+y1-x1)):
                row2 = sparse[y2]
                min_j = bisect_left(sparse[y2], min_x2)
                x3 = x1 + y2 - y1
                for j in range(min_j, len(row2)):
                    x2 = row2[j]
                    if x2 >= x1:
                        break
                    y3 = (y1 + x1 - x2)
                    x4 = (x2 + y2 - y1)
                    y4 = (y2 + x1 - x2)

                    if 0 <= x4 < g.width and 0 <= y4 < g.height:
                        count += g[x3,y3] and g[x4,y4]
    return count

def main():
    g = Grid.read(stdin.read(), lambda x: x=='#')
    print(part1(g))
    print(part2(g))

main()
