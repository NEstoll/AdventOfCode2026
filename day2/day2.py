from io import TextIOWrapper

waypointOrder = "roygbv"

def partOne(input: TextIOWrapper):
    distance = 0
    curr = 0
    for char in input.readline().strip():
        next = waypointOrder.find(char)
        if next <= curr:
            next = next + len(waypointOrder)
        distance += next-curr
        curr = next%len(waypointOrder)
    return distance
    pass

def partTwo(input: TextIOWrapper):
    charCounts = [0, 0, 0, 0, 0, 0]
    for char in input.readline().strip():
        charCounts[waypointOrder.find(char)] += 1
    curr = 0
    total = 0
    while sum(charCounts) > 0:
        for i in range(6, 0, -1):
            if charCounts[(curr+i)%6] > 0:
                curr = (curr+i)%6
                charCounts[curr] -= 1
                total += i
                break
    return total