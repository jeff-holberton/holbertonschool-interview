#!/usr/bin/python3
"""Island Perimeter"""


def island_perimeter(grid):
    """Island Perimeter function"""
    perimeter = 0
    height = len(grid)
    try:
        width = len(grid[0])
    except IndexError:
        width = 0
    for i, row in enumerate(grid):
        for j, n in enumerate(row):
            if n == 1:
                if j - 1 >= 0 and row[j - 1] == 0:
                    perimeter += 1
                elif j - 1 < 0:
                    perimeter += 1
                if i - 1 >= 0 and grid[i - 1][j] == 0:
                    perimeter += 1
                elif i - 1 < 0:
                    perimeter += 1
                if j + 1 < width and row[j + 1] == 0:
                    perimeter += 1
                elif j + 1 >= width:
                    perimeter += 1
                if i + 1 < height and grid[i + 1][j] == 0:
                    perimeter += 1
                elif i + 1 >= height:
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
