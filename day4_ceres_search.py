# Advent of Code 2024 - Day 4: Ceres Search
# Usage:
#   python ceres_search.py < input.txt
# or
#   python ceres_search.py path/to/input.txt
#
# Prints two lines:
#   Part 1: <count of XMAS>
#   Part 2: <count of X-MAS patterns>

import sys
from pathlib import Path

WORD = "XMAS"

DIRS_8 = [
    (-1, 0),  # up
    (1, 0),   # down
    (0, -1),  # left
    (0, 1),   # right
    (-1, -1), # up-left
    (-1, 1),  # up-right
    (1, -1),  # down-left
    (1, 1),   # down-right
]

def read_grid(args):
    if len(args) >= 2:
        p = Path(args[1])
        data = p.read_text().splitlines()
    else:
        data = sys.stdin.read().splitlines()
    # strip any empty lines around
    data = [line.strip() for line in data if line.strip()]
    return data

def in_bounds(r, c, R, C):
    return 0 <= r < R and 0 <= c < C

def count_xmas(grid):
    R, C = len(grid), len(grid[0])
    w = WORD
    total = 0
    for r in range(R):
        for c in range(C):
            if grid[r][c] != w[0]:
                continue
            for dr, dc in DIRS_8:
                ok = True
                for i in range(1, len(w)):
                    nr, nc = r + dr * i, c + dc * i
                    if not in_bounds(nr, nc, R, C) or grid[nr][nc] != w[i]:
                        ok = False
                        break
                if ok:
                    total += 1
    return total

def count_x_mas(grid):
    # Part 2: count 'X-MAS' - an 'A' where both diagonals form 'MAS' in some direction
    # For position (r,c)=='A', diagonals:
    #  diag1: (r-1,c-1) and (r+1,c+1)
    #  diag2: (r-1,c+1) and (r+1,c-1)
    # Both pairs must be exactly one 'M' and one 'S' each.
    R, C = len(grid), len(grid[0])
    total = 0
    for r in range(1, R-1):
        for c in range(1, C-1):
            if grid[r][c] != 'A':
                continue
            d1 = (grid[r-1][c-1], grid[r+1][c+1])
            d2 = (grid[r-1][c+1], grid[r+1][c-1])
            if set(d1) == {'M','S'} and set(d2) == {'M','S'}:
                total += 1
    return total

def main():
    grid = read_grid(sys.argv)
    if not grid:
        print("Part 1: 0")
        print("Part 2: 0")
        return
    # Validate rectangular
    width = len(grid[0])
    assert all(len(row) == width for row in grid), "Input must be a rectangular grid"
    p1 = count_xmas(grid)
    p2 = count_x_mas(grid)
    print(f"Part 1: {p1}")
    print(f"Part 2: {p2}")

if __name__ == "__main__":
    main()
