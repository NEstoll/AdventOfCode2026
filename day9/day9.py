from io import TextIOWrapper
import sys

shapes = "#.|-F7LJ"
costs = [0, 0, 2, 3, 5, 7, 11, 13]
costs = {shapes[i]:costs[i] for i in range(8)}

def partOne(input: TextIOWrapper):
    board = []
    for line in input:
        board.append([x for x in line.strip()])
    count = -1
    while count != len(board)*len(board[0]):
        count = 0
        for r in range(len(board)):
            for c in range(len(board[r])):
                if board[r][c] != ".":
                    count += 1
                    continue
                top = r-1 >= 0 and board[r-1][c] in "F7|"
                bot= r+1 < len(board) and board[r+1][c] in "LJ|"
                left= c-1 >= 0 and board[r][c-1] in "FL-"
                right = c+1 < len(board[r]) and board[r][c+1] in "7J-"
                topDot = r-1 >= 0 and board[r-1][c] == "." or top
                botDot = r+1 < len(board) and board[r+1][c] == "." or bot
                leftDot = c-1 >= 0 and board[r][c-1] == "." or left
                rightDot = c+1 < len(board[r]) and board[r][c+1] == "." or right
                if top and right and not bot and not left:
                    board[r][c] = "L"
                elif top and bot and not right and not left:
                    board[r][c] = "|"
                elif top and left and not right and not bot:
                    board[r][c] = "J"
                elif left and bot and not right and not top:
                    board[r][c] = "7"
                elif left and right and not top and not bot:
                    board[r][c] = "-"
                elif right and bot and not top and not left:
                    board[r][c] = "F"
                else:
                    if topDot and rightDot and not botDot and not leftDot:
                        board[r][c] = "L"
                    elif topDot and botDot and not rightDot and not leftDot:
                        board[r][c] = "|"
                    elif topDot and leftDot and not rightDot and not botDot:
                        board[r][c] = "J"
                    elif leftDot and botDot and not rightDot and not topDot:
                        board[r][c] = "7"
                    elif leftDot and rightDot and not topDot and not botDot:
                        board[r][c] = "-"
                    elif rightDot and botDot and not topDot and not leftDot:
                        board[r][c] = "F"
                    else:
                        count +=1
    if len(board) < 20:
        print("\n".join(["".join(x) for x in board]))
        totalCost = [[costs[board[r][c]]*(1+r+(1000*c)) for c in range(len(board[r]))] for r in range(len(board))]
        # print("\n".join([",".join([str(i) for i in x]) for x in totalCost]))
    return sum([sum([costs[board[r][c]]*(1+r+(1000*c)) for c in range(len(board[r]))]) for r in range(len(board))])

    pass

def partTwo(input: TextIOWrapper):
    board = []
    connected = []
    for line in input:
        board.append([x for x in line.strip()])
        connected.append([False for x in line.strip()])
    count = -1
    while count != len(board)*len(board[0]):
        count = 0
        for r in range(len(board)):
            for c in range(len(board[r])):
                if board[r][c] != ".":
                    count += 1
                    continue
                top = r-1 >= 0 and board[r-1][c] in "F7|"
                bot= r+1 < len(board) and board[r+1][c] in "LJ|"
                left= c-1 >= 0 and board[r][c-1] in "FL-"
                right = c+1 < len(board[r]) and board[r][c+1] in "7J-"
                topDot = r-1 >= 0 and board[r-1][c] == "." or top
                botDot = r+1 < len(board) and board[r+1][c] == "." or bot
                leftDot = c-1 >= 0 and board[r][c-1] == "." or left
                rightDot = c+1 < len(board[r]) and board[r][c+1] == "." or right
                if top and right and not bot and not left:
                    board[r][c] = "L"
                elif top and bot and not right and not left:
                    board[r][c] = "|"
                elif top and left and not right and not bot:
                    board[r][c] = "J"
                elif left and bot and not right and not top:
                    board[r][c] = "7"
                elif left and right and not top and not bot:
                    board[r][c] = "-"
                elif right and bot and not top and not left:
                    board[r][c] = "F"
                else:
                    if topDot and rightDot and not botDot and not leftDot:
                        board[r][c] = "L"
                    elif topDot and botDot and not rightDot and not leftDot:
                        board[r][c] = "|"
                    elif topDot and leftDot and not rightDot and not botDot:
                        board[r][c] = "J"
                    elif leftDot and botDot and not rightDot and not topDot:
                        board[r][c] = "7"
                    elif leftDot and rightDot and not topDot and not botDot:
                        board[r][c] = "-"
                    elif rightDot and botDot and not topDot and not leftDot:
                        board[r][c] = "F"
                    else:
                        count +=1
    regions = []
    for r in range(len(board)):
        for c in range(len(board[r])):
            if board[r][c] == "." and not (True in [(r,c) in region[1] for region in regions]):
                queue = [(r,c)]
                region = []
                exits = 0
                while len(queue) > 0:
                    x, y = queue.pop()
                    if board[x][y] == "." and not (x, y) in region:
                        region.append((x, y))
                        top = x-1 >= 0 and board[x-1][y] in "F7|"
                        bot = x+1 < len(board) and board[x+1][y] in "LJ|"
                        left = y-1 >= 0 and board[x][y-1] in "FL-"
                        right = y+1 < len(board[r]) and board[x][y+1] in "7J-"
    
                        topDot = x-1 >= 0 and board[x-1][y] == "."
                        botDot = x+1 < len(board) and board[x+1][y] == "."
                        leftDot = y-1 >= 0 and board[x][y-1] == "."
                        rightDot = y+1 < len(board[r]) and board[x][y+1] == "."

                        if top:
                            exits += 1
                        if bot:
                            exits += 1
                        if left:
                            exits += 1
                        if right:
                            exits += 1
                        if topDot:
                            queue.append((x-1, y))
                        if botDot:
                            queue.append((x+1, y))
                        if leftDot:
                            queue.append((x, y-1))
                        if rightDot:
                            queue.append((x, y+1))
                regions.append((exits, region))
    sys.setrecursionlimit(20000)
    print(len(regions), "regions")
    global minDots
    minDots = None
    connect(0, 0, board, (0, -1), regions)
    print("min:", minDots)      



    
    if len(board) < 20:
        print("\n".join(["".join(x) for x in board]))
        totalCost = [[costs[board[r][c]]*(1+r+(1000*c)) for c in range(len(board[r]))] for r in range(len(board))]
        # print("\n".join([",".join([str(i) for i in x]) for x in totalCost]))
    return sum([sum([costs[board[r][c]]*(1+r+(1000*c)) for c in range(len(board[r]))]) for r in range(len(board))])
    pass

minDots = None
def connect(r, c, board, direction, visited):
    global minDots
    if (r, c) == (0, 0):
        if minDots is None:
            minDots = sum([sum([1 for x in r if x == "."]) for r in board])
            print(minDots)
            stop=1
        else:
            if sum([sum([1 for x in r if x == "."]) for r in board]) < minDots:
                minDots = sum([sum([1 for x in r if x == "."]) for r in board])
                print(minDots)
                stop=1
            return sum([sum([1 for x in r if x == "."]) for r in board]) == 0
    top = r-1 >= 0 and board[r-1][c] in "F7|"
    bot = r+1 < len(board) and board[r+1][c] in "LJ|"
    left = c-1 >= 0 and board[r][c-1] in "FL-"
    right = c+1 < len(board[r]) and board[r][c+1] in "7J-"
    
    topDot = r-1 >= 0 and board[r-1][c] == "." or top
    botDot = r+1 < len(board) and board[r+1][c] == "." or bot
    leftDot = c-1 >= 0 and board[r][c-1] == "." or left
    rightDot = c+1 < len(board[r]) and board[r][c+1] == "." or right
    if board[r][c] != ".":
        for i in range(len(visited)):
            region = visited[i]
            if (r-direction[0], c-direction[1]) in region[1]:
                visited[i] = (region[0]-2, region[1])
                if region[0] <= 2:
                    for x, y in region[1]:
                        if board[x][y] == ".":
                            return False
                    # print("region", i, "done")
                    break
            
        match board[r][c]:
            case "F":
                if direction == (0, -1):
                    return connect(r+1, c, board, (1, 0), visited)
                else:
                    return connect(r, c+1, board, (0, 1), visited)
            case "L":
                if direction == (0, -1):
                    return connect(r-1, c, board, (-1, 0), visited)
                else:
                    return connect(r, c+1, board, (0, 1), visited)
            case "J":
                if direction == (0, 1):
                    return connect(r-1, c, board, (-1, 0), visited)
                else:
                    return connect(r, c-1, board, (0, -1), visited)
            case "7":
                if direction == (0, 1):
                    return connect(r+1, c, board, (1, 0), visited)
                else:
                    return connect(r, c-1, board, (0, -1), visited)
            case "|":
                if direction == (1, 0):
                    return connect(r+1, c, board, direction, visited)
                else:
                    return connect(r-1, c, board, direction, visited)
            case "-":
                if direction == (0, 1):
                    return connect(r, c+1, board, direction, visited)
                else:
                    return connect(r, c-1, board, direction, visited)
    else:
        oldCount = 0
        regionIndex = -1
        for i in range(len(visited)):
            region = visited[i]
            if (r, c) in region[1]:
                regionIndex = i
                oldCount = region[0]
        match direction:
            case (1, 0):
                if botDot and not (left or right):
                    board[r][c] = "|"
                    if connect(r+1, c, board, (1, 0), visited):
                        return True
                    elif bot:
                        board[r][c] = "."
                        if regionIndex != -1:
                            visited[regionIndex] = (oldCount, visited[regionIndex][1])
                        return False
                    if regionIndex != -1:
                        visited[regionIndex] = (oldCount, visited[regionIndex][1])
                    board[r][c] = "."
                if rightDot and not (bot or left):
                    board[r][c] = "L"
                    if connect(r, c+1, board, (0, 1), visited):
                        return True
                    elif right:
                        board[r][c] = "."
                        if regionIndex != -1:
                            visited[regionIndex] = (oldCount, visited[regionIndex][1])
                        return False
                    if regionIndex != -1:
                        visited[regionIndex] = (oldCount, visited[regionIndex][1])
                    board[r][c] = "."
                if leftDot and not (bot or right):
                    board[r][c] = "J"
                    if connect(r, c-1, board, (0, -1), visited):
                        return True
                    elif left:
                        board[r][c] = "."
                        if regionIndex != -1:
                            visited[regionIndex] = (oldCount, visited[regionIndex][1])
                        return False
                    if regionIndex != -1:
                        visited[regionIndex] = (oldCount, visited[regionIndex][1])
                    board[r][c] = "."
            case (-1, 0):
                if topDot and not (right or left):
                    board[r][c] = "|"
                    if connect(r-1, c, board, (-1, 0), visited):
                        return True
                    elif top:
                        board[r][c] = "."
                        if regionIndex != -1:
                            visited[regionIndex] = (oldCount, visited[regionIndex][1])
                        return False
                    if regionIndex != -1:
                        visited[regionIndex] = (oldCount, visited[regionIndex][1])
                    board[r][c] = "."
                if rightDot and not (top or left):
                    board[r][c] = "F"
                    if connect(r, c+1, board, (0, 1), visited):
                        return True
                    elif right:
                        board[r][c] = "."
                        if regionIndex != -1:
                            visited[regionIndex] = (oldCount, visited[regionIndex][1])
                        return False
                    if regionIndex != -1:
                        visited[regionIndex] = (oldCount, visited[regionIndex][1])
                    board[r][c] = "."
                if leftDot and not (top or right):
                    board[r][c] = "7"
                    if connect(r, c-1, board, (0, -1), visited):
                        return True
                    elif left:
                        board[r][c] = "."
                        if regionIndex != -1:
                            visited[regionIndex] = (oldCount, visited[regionIndex][1])
                        return False
                    if regionIndex != -1:
                        visited[regionIndex] = (oldCount, visited[regionIndex][1])
                    board[r][c] = "."
            case (0, 1):
                if rightDot and not (bot or top):
                    board[r][c] = "-"
                    if connect(r, c+1, board, (0, 1), visited):
                        return True
                    elif right:
                        board[r][c] = "."
                        if regionIndex != -1:
                            visited[regionIndex] = (oldCount, visited[regionIndex][1])
                        return False
                    if regionIndex != -1:
                        visited[regionIndex] = (oldCount, visited[regionIndex][1])
                    board[r][c] = "."
                if topDot and not (bot or right):
                    board[r][c] = "J"
                    if connect(r-1, c, board, (-1, 0), visited):
                        return True
                    elif top:
                        board[r][c] = "."
                        if regionIndex != -1:
                            visited[regionIndex] = (oldCount, visited[regionIndex][1])
                        return False
                    if regionIndex != -1:
                        visited[regionIndex] = (oldCount, visited[regionIndex][1])
                    board[r][c] = "."
                if botDot and not (right or top):
                    board[r][c] = "7"
                    if connect(r+1, c, board, (1, 0), visited):
                        return True
                    elif bot:
                        board[r][c] = "."
                        if regionIndex != -1:
                            visited[regionIndex] = (oldCount, visited[regionIndex][1])
                        return False
                    if regionIndex != -1:
                        visited[regionIndex] = (oldCount, visited[regionIndex][1])
                    board[r][c] = "."
            case (0, -1):
                if leftDot and not (top or bot):
                    board[r][c] = "-"
                    if connect(r, c-1, board, (0, -1), visited):
                        return True
                    elif left:
                        board[r][c] = "."
                        if regionIndex != -1:
                            visited[regionIndex] = (oldCount, visited[regionIndex][1])
                        return False
                    if regionIndex != -1:
                        visited[regionIndex] = (oldCount, visited[regionIndex][1])
                    board[r][c] = "."
                if topDot and not (left or bot):
                    board[r][c] = "L"
                    if connect(r-1, c, board, (-1, 0), visited):
                        return True
                    elif top:
                        board[r][c] = "."
                        if regionIndex != -1:
                            visited[regionIndex] = (oldCount, visited[regionIndex][1])
                        return False
                    if regionIndex != -1:
                        visited[regionIndex] = (oldCount, visited[regionIndex][1])
                    board[r][c] = "."
                if botDot and not (top or left):
                    board[r][c] = "F"
                    if connect(r+1, c, board, (1, 0), visited):
                        return True
                    elif bot:
                        board[r][c] = "."
                        if regionIndex != -1:
                            visited[regionIndex] = (oldCount, visited[regionIndex][1])
                        return False
                    if regionIndex != -1:
                        visited[regionIndex] = (oldCount, visited[regionIndex][1])
                    board[r][c] = "."
        return False