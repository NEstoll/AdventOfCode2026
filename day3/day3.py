from io import TextIOWrapper

def partOne(input: TextIOWrapper):
    grid = []
    for line in input:
        row = []
        for char in line.strip():
            if char == "#":
                row.append(True)
            else:
                row.append(False)
        grid.append(row)
    count = 0
    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c]:
                for i in range(1, min(len(grid)-r, len(grid[r])-c)):
                    if grid[r][c+i] and grid[r+i][c] and grid[r+i][c+i]:
                        count += 1
    return count

    pass

def partTwo(input: TextIOWrapper):
    grid = []
    for line in input:
        row = []
        for char in line.strip():
            if char == "#":
                row.append(True)
            else:
                row.append(False)
        grid.append(row)
    count = 0
    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c]:
                for i in range(1, min(len(grid)-r, len(grid[r])-c)):
                    for j in range(-i, i):
                        if r+j < 0 or c-j < 0 or r+i+j >= len(grid) or c+i-j >= len(grid[r]):
                            continue
                        if grid[r+j][c+i] and grid[r+i][c-j] and grid[r+i+j][c+i-j]:
                            count += 1
                            # print(r, c, i, j)
                            # print(grid[r+j])
    return count
    pass