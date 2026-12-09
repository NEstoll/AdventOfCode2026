from io import TextIOWrapper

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
        print("\n".join([",".join([str(i) for i in x]) for x in totalCost]))
    return sum([sum([costs[board[r][c]]*(1+r+(1000*c)) for c in range(len(board[r]))]) for r in range(len(board))])

    pass

def partTwo(input: TextIOWrapper):
    board = []
    connected = []
    for line in input:
        board.append([x for x in line.strip()])
        connected.append([False for x in line.strip()])
    connected[0][0] = True
    count = -1
    while count != len(board)*len(board[0]):
        count = 0
        for r in range(len(board)):
            for c in range(len(board[r])):
                if board[r][c] != ".":
                    count += 1
                    continue
                top = r-1 >= 0 and board[r-1][c] in "F7|"
                bot = r+1 < len(board) and board[r+1][c] in "LJ|"
                left = c-1 >= 0 and board[r][c-1] in "FL-"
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
        print("\n".join([",".join([str(i) for i in x]) for x in totalCost]))
    return sum([sum([costs[board[r][c]]*(1+r+(1000*c)) for c in range(len(board[r]))]) for r in range(len(board))])
    pass

def connects(loc1, loc2, board):
    start = board[loc1[0]][loc1[1]]
    if start == "." or start == "#":
        return False
    end = board[loc2[0]][loc2[1]]
    if end == "." or end == "#":
        return False