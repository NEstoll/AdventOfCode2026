from io import TextIOWrapper

def partOne(input: TextIOWrapper):
    connections = {}
    for line in input:
        connections[int(line.strip().split("-")[0])] = [int(x) for x in line.strip().split("-")[1].split(",")]
    new = {}
    for light, connection in connections.items():
        for other in connection:
            new[other] = new.get(other, connections.get(other, [])) + [light]
        new[light] = new.get(light, connections[light])
    connections = new
    diagonals = []
    for light, connection in connections.items():
        if len(connection) == 2:
            diagonals.append(light)
            break
    i = 0
    sides = []
    while True:
        corners = {}
        for other in [x for x in connections[diagonals[i]] if not x in sides]:
            sides.append(other)
            for third in connections[other]:
                corners[third] = corners.get(third, 0)+1
        next = None
        for x, count in corners.items():
            if count == 2 and x not in diagonals:
                next = x
                break
        if next is not None:
            diagonals.append(next)
        else:
            break
        i += 1
    return diagonals[len(diagonals)//2]

    pass

def partTwo(input: TextIOWrapper):
    connections = {}
    for line in input:
        connections[int(line.strip().split("-")[0])] = [int(x) for x in line.strip().split("-")[1].split(",")]
    new = {}
    for light, connection in connections.items():
        for other in connection:
            new[other] = new.get(other, connections.get(other, [])) + [light]
        new[light] = new.get(light, connections[light])
    connections = new
    diagonals = []
    for light, connection in connections.items():
        if len(connection) == 2:
            diagonals.append(light)
            break
    grid = [[None]*int(len(connections)**.5) for i in range(int(len(connections)**.5))]
    grid[0][0] = diagonals[0]
    grid[0][1] = connections[diagonals[0]].pop()
    connections[grid[0][1]].remove(grid[0][0])
    queue = []
    queue.append((grid[0][0], (0, 0)))
    queue.append((grid[0][1], (0, 1)))
    last = 0
    while sum([sum([1 for y in x if y is None]) for x in grid]) > 0:
        if (last == sum([sum([1 for y in x if y is None]) for x in grid])):
            stop = 0
        last = sum([sum([1 for y in x if y is None]) for x in grid])
        for og, connecting in {x:y[0] for x,y in connections.items() if len(y) == 1}.items():
            if og == 1138:
                stop = 0
            for x in range(len(grid)):
                for y in range(len(grid[x])):
                    if grid[x][y] is not None:
                        continue
                    if x+1 < len(grid) and grid[x+1][y] is og:
                        grid[x][y] = connecting
                        connections.pop(og)
                        connections[connecting].remove(og)
                    if x-1 >= 0 and grid[x-1][y] is og:
                        if grid[x][y] is not None:
                            error =1
                        grid[x][y] = connecting
                        connections.pop(og)
                        connections[connecting].remove(og)
                    if y+1 < len(grid[x]) and grid[x][y+1] is og:
                        if grid[x][y] is not None:
                            error =1
                        grid[x][y] = connecting
                        connections.pop(og)
                        connections[connecting].remove(og)
                    if y-1 >= 0 and grid[x][y-1] is og:
                        if grid[x][y] is not None:
                            error =1
                        grid[x][y] = connecting
                        connections.pop(og)
                        connections[connecting].remove(og)
        for x in range(len(grid)):
            for y in range(len(grid[x])):
                if grid[x][y] is not None:
                    continue
                adjacent = set()
                if x+1 < len(grid) and grid[x+1][y] is not None:
                    adjacent.add(grid[x+1][y])
                if x-1 >= 0 and grid[x-1][y] is not None:
                    adjacent.add(grid[x-1][y])
                if y+1 < len(grid[x]) and grid[x][y+1] is not None:
                    adjacent.add(grid[x][y+1])
                if y-1 >= 0 and grid[x][y-1] is not None:
                    adjacent.add(grid[x][y-1])
                if len(adjacent) >= 2:
                    matching = {l:c for l, c in connections.items() if adjacent.issubset(c)}
                    if len(matching) == 1:
                        light, connection = next(iter(matching.items()))
                        grid[x][y] = light
                        for other in adjacent:
                            connections[other].remove(light)
                            connection.remove(other)
    

    if len(grid) <= 3:
        goal = 7
        pos1 = (11, 20)
        pos2 = (10, 22)
        pos3 = (12, 20)
    else:
        goal = 2026
        pos1 = (47, 30)
        pos2 = (29, 59)
        pos3 = (56, 35)
        
    x1, y1 = [(grid.index(x), x.index(1)) for x in grid if 1 in x][0]
    x2, y2 = [(grid.index(x), x.index(2)) for x in grid if 2 in x][0]
    x3, y3 = [(grid.index(x), x.index(3)) for x in grid if 3 in x][0]
    real = [(grid.index(x), x.index(goal)) for x in grid if goal in x][0]
    diff1_2 = (pos1[0]-pos2[0], pos1[1]-pos2[1])
    diff1_3 = (pos1[0]-pos3[0], pos1[1]-pos3[1])
    xOffset = 0
    yOffset = 0
    if x1-x2 == diff1_2[0] and x1-x3 == diff1_3[0]:
        xOffset = x1-real[0]
    elif x2-x1 == diff1_2[0] and x3-x1 == diff1_3[0]:
        xOffset = real[0]-x1
    elif y1-y2 == diff1_2[0] and y1-y3 == diff1_3[0]:
        xOffset = y1-real[1]
    else:
        xOffset = real[1]-y1
    if y1-y2 == diff1_2[1] and y1-y3 == diff1_3[1]:
        yOffset = y1-real[1]
    elif y2-y1 == diff1_2[1] and y3-y1 == diff1_3[1]:
        yOffset = real[1]-y1
    elif x1-x2 == diff1_2[1] and x1-x3 == diff1_3[1]:
        yOffset = x1-real[0]
    else:
        yOffset = real[0]-x1
    real = (pos1[0] - xOffset, pos1[1] - yOffset)

    return str(real[0]) + "," + str(real[1])

