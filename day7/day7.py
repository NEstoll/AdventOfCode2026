from io import TextIOWrapper

def partOne(input: TextIOWrapper):
    locations = {}
    for line in input:
        if "at" in line:
            locations[line.split(" ")[0]] = (0, tuple([int(x) for x in line.split(" ")[3].strip().split(",")]))
        elif "from" in line:
            locations[line.split(" ")[0]] = (line.split(" ")[4].strip(), tuple([int(x) for x in line.split(" ")[2].strip().split(",")]))
        else:
            locations[line.split(" ")[0]] = (line.split(" ")[3].strip(), line.split(" ")[5].strip())
    return ",".join([ str(x) for x in find("SHOVEL", locations)])


    pass

def partTwo(input: TextIOWrapper):
    locations = {}
    for line in input:
        if "at" in line:
            locations[line.split(" ")[0]] = locations.get(line.split(" ")[0], []) + [(0, tuple([int(x) for x in line.split(" ")[3].strip().split(",")]))]
        elif "from" in line:
            locations[line.split(" ")[0]] = locations.get(line.split(" ")[0], []) + [(line.split(" ")[4].strip(), tuple([int(x) for x in line.split(" ")[2].strip().split(",")]))]
        else:
            locations[line.split(" ")[0]] = locations.get(line.split(" ")[0], []) + [(line.split(" ")[3].strip(), line.split(" ")[5].strip())]
    for location, equations in {x:y for x,y in locations.items()}.items():
        if equations[0] == 0:
            continue
        for part1, part2 in equations:
            if part1 != 0:
                if isinstance(part2, tuple):
                    locations[part1] = locations.get(part1, []) + [(location, (-1*part2[0], -1*part2[1]))]
                else:
                    for e1, e2 in equations:
                        if part1 == e1 and part2 != e2:
                            locations[part2] = locations.get(part2, []) + [(e2, (0, 0))]
                        elif part1 == e2 and part2 != e1:
                            locations[part2] = locations.get(part2, []) + [(e1, (0, 0))]
                        elif part2 == e1 and part1 != e2:
                            locations[part1] = locations.get(part1, []) + [(e2, (0, 0))]
                        elif part2 == e2 and part1 != e1:
                            locations[part1] = locations.get(part1, []) + [(e1, (0, 0))]
                    part1eq = [x for x in locations.get(part1, []) if x[0] != 0 and isinstance(x[1], tuple)]
                    part2eq = [x for x in locations.get(part2, []) if x[0] != 0 and isinstance(x[1], tuple)]
                    for x in part1eq:
                        for y in part2eq:
                            if x[0] == y[0]:
                                first = x[1]
                                second = y[1]
                                mid = (first[0] + (second[0]-first[0])/2, first[1] + (second[1]-first[1])/2)
                                locations[location].append((x[0], mid))
                                locations[x[0]] = location.get(x[0], []) + [(location, (mid[0]*-1, mid[1]*-1))]

                    
    last = -1
    solvedLocations = {}
    while not "X" in solvedLocations:
        curr = len(solvedLocations)
        if last == curr:
            stop = 1
        last = curr
        for location, equations in {x:y for x,y in locations.items()}.items():
            if not location in solvedLocations:
                for part1, part2 in equations:
                    if part1 == 0:
                        solvedLocations[location] = part2
                    elif isinstance(part2, tuple):
                        if part1 in solvedLocations:
                            base = solvedLocations[part1]
                            solvedLocations[location] = (base[0] + part2[0], base[1] + part2[1])
                    else:
                        if part1 in solvedLocations and part2 in solvedLocations:
                            first = solvedLocations[part1]
                            second = solvedLocations[part2]
                            solvedLocations[location] = (first[0] + (second[0]-first[0])/2, first[1] + (second[1]-first[1])/2)
                        else:
                            part1eq = [x for x in locations.get(part1, []) if x[0] != 0 and isinstance(x[1], tuple)]
                            part2eq = [x for x in locations.get(part2, []) if x[0] != 0 and isinstance(x[1], tuple)]
                            for x in part1eq:
                                for y in part2eq:
                                    if x[1][0] == y[1][0] * -1 and x[1][1] == y[1][1] * -1 or x[1][0] == y[1][0] and x[1][1] == y[1][1]:
                                        for l, e in locations.items():
                                            if len([x for x in equations if x[0] == l]) > 0:
                                                continue
                                            for eq in e:
                                                if eq[0] == x[0] and eq[1] == y[0] or eq[0] == y[0] and eq[1] == x[0]:
                                                    # locations[l] = locations[l] + [(location, ((x[1][0]+y[1][0])/2, (x[1][1]+y[1][1])/2))]
                                                    locations[location] = locations[location] + [(l, ((x[1][0]+y[1][0])/2, (x[1][1]+y[1][1])/2))]
                            for l, e in locations.items():
                                for eq in e:
                                    if eq[0] == 0 or len([x for x in equations if x[0] == l]) > 0:
                                        continue
                                    if eq[0] == part1 and eq[1] == part2 or eq[0] == part2 and eq[1] == part1:
                                        locations[location] = locations[location] + [(l, (0, 0))]

            if location in solvedLocations:
                solved = solvedLocations[location]
                remove = True
                for part1, part2 in equations:
                    if part1 == 0:
                        continue
                    if isinstance(part2, tuple):
                        if not part1 in solvedLocations:
                            locations[part1] = locations.get(part1, []) + [(0, (solved[0] - part2[0], solved[1] - part2[1]))]
                    else:
                        if part1 in solvedLocations:
                            if not part2 in solvedLocations:
                                first = solvedLocations[part1]
                                locations[part2] = locations.get(part2, []) + [(0, (first[0] + (solved[0]-first[0])*2, first[1] + (solved[1]-first[1])*2))]
                        elif part2 in solvedLocations:
                            if not part1 in solvedLocations:
                                second = solvedLocations[part2]
                                locations[part1] = locations.get(part1, []) + [(0, (second[0] + (solved[0]-second[0])*2, second[1] + (solved[1]-second[1])*2))]
                        else:
                            remove = False
                if remove:
                    locations.pop(location)

    
    stop = 1
    return ",".join([ str(int(x)) for x in solvedLocations["X"]])

def find(goal, locations):
    part1, part2 = locations[goal]
    if part1 == 0:
        return part2
    else:
        if isinstance(part2, tuple):
            base = find(part1, locations)
            return (base[0] + part2[0], base[1] + part2[1])
        else:
            first = find(part1, locations)
            second = find(part2, locations)
            return (first[0] + (second[0]-first[0])//2, first[1] + (second[1]-first[1])//2)

