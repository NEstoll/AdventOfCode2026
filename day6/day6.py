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
    grid = [[None]*int(len(connections)**.5) for i in range(int(len(connections)**.5))]
    next = diagonals[0]
    grid[0][0] = next
    while len(connections) > 0:
        pass
    return 0