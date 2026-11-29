#!/usr/bin/python3
"""Island Perimeter"""

def island_perimeter(grid):
    """Island Perimeter function"""
    perimeter = 0
    for i, row in enumerate(grid):
        for j, n in enumerate(row):
            if n == 1:
                try:
                    if row[j - 1] == 0:
                        perimeter += 1
                except IndexError:
                    perimeter += 1
                try:
                    if grid[i - 1][j] == 0:
                        perimeter += 1
                except IndexError:
                    perimeter += 1
                try:
                    if row[j + 1] == 0:
                        perimeter += 1
                except IndexError:
                    perimeter += 1
                try:
                    if grid[i + 1][j] == 0:
                        perimeter += 1
                except IndexError:
                    perimeter += 1
    return perimeter


if __name__ == "__main__":
    grid = [
        [0, 0, 0, 0, 0, 0],
        [0, 1, 1, 1, 0, 0],
        [0, 1, 1, 1, 0, 0],
        [0, 1, 1, 1, 0, 0]
    ]
    print(island_perimeter(grid))
