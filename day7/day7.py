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

    while locations["X"][0] != 0:
        for location, equations in {x:y for x,y in locations.items()}.items():
            if equations[0] == 0:
                continue
            solved = None
            for part1, part2 in equations:
                if part1 == 0:
                    solved = part2
                elif isinstance(part2, tuple) and locations.get(part1, [1])[0] == 0:
                    base = locations[part1][1]
                    solved = (base[0] + part2[0], base[1] + part2[1])
                elif locations.get(part1, [1])[0] == 0 and locations.get(part2, [1])[0] == 0:
                    first = locations[part1][1]
                    second = locations[part2][1]
                    solved = (first[0] + (second[0]-first[0])//2, first[1] + (second[1]-first[1])//2)
            if solved is not None:
                for part1, part2 in equations:
                    if part1 == 0:
                        continue
                    if isinstance(part2, tuple) and isinstance(locations.get(part1, (1)), list):
                        locations[part1].append((0, (solved[0] - part2[0], solved[1] - part2[1])))
                    elif locations.get(part1, [1])[0] == 0 and not isinstance(locations.get(part2, [1]), tuple):
                        first = locations[part1][1]
                        locations[part2] = locations.get(part2, []) + [(0, (first[0] + (solved[0]-first[0])*2, first[1] + (solved[1]-first[1])*2))]
                    elif locations.get(part2, [1])[0] == 0 and not isinstance(locations.get(part1, [1]), tuple):
                        second = locations[part2][1]
                        locations[part1] = locations.get(part1, []) + [(0, (second[0] + (solved[0]-second[0])*2, second[1] + (solved[1]-second[1])*2))]
                locations[location] = (0, solved)

    
    
    return ",".join([ str(x) for x in locations["X"][1]])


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

