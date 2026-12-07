from io import TextIOWrapper

def partOne(input: TextIOWrapper):
    buttons = []
    for part in input.readlines()[0].strip().split(" "):
        match part[1]:
            case '*':
                buttons.append(lambda x, y=int(part[2:-1]): x*y)
            case '/':
                buttons.append(lambda x, y=int(part[2:-1]): x//y)
            case 'o':
                buttons.append(lambda x: int(oct(x)[2:]))
            case 'b':
                buttons.append(lambda x: str(x)[:-1])
            case _:
                if (part[2] == '-'):
                    buttons.append(lambda x, y=part[1:2], z=part[4:5]: int("".join([c if c != y else z for c in str(x)])))
                else:
                    buttons.append(lambda x, y=part[1:-1]: int(str(x)+y))
    nums = [0]
    for i in range(0, 3):
        new = set()
        for button in buttons:
            for x in nums:
                val = button(x)
                if isinstance(val, str):
                    if val == "":
                        val = 0
                    else:
                        val = int(val)
                new.add(val)
        nums = new
    return sum(nums)

def partTwo(input: TextIOWrapper):
    buttons = []
    for part in input.readlines()[0].strip().split(" "):
        match part[1]:
            case '*':
                buttons.append(lambda x, y=int(part[2:-1]): x*y)
            case '/':
                buttons.append(lambda x, y=int(part[2:-1]): x//y)
            case 'o':
                buttons.append(lambda x: int(oct(x)[2:]))
            case 'b':
                buttons.append(lambda x: str(x)[:-1])
            case _:
                if (part[2] == '-'):
                    buttons.append(lambda x, y=part[1:2], z=part[4:5]: int("".join([c if c != y else z for c in str(x)])))
                else:
                    buttons.append(lambda x, y=part[1:-1]: int(str(x)+y))
    nums = [0]
    total = 0
    while total < len(nums):
        total = len(nums)
        new = set()
        for button in buttons:
            for x in nums:
                val = button(x)
                if isinstance(val, str):
                    if val == "":
                        val = 0
                    else:
                        val = int(val)
                if val > 9999:
                    new.add(x)
                else:
                    new.add(val)
        nums = new
    return sum(nums)