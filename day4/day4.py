from io import TextIOWrapper
colors = "roygbv"

def partOne(input: TextIOWrapper):
    total = 0
    for line in input:
        parts = [""]
        for i in range(len(line.strip())):
            if line[i] == "?":
                parts = [l + c for l in parts for c in colors]
            else:
                parts = [l + line[i] for l in parts]
            matching = [l for l in parts]
            stop = True
            for c in range(len(line.strip())-i):
                char = line[c+i]
                if char == "?":
                    continue
                matching = [l for l in matching if l[(i+c)%len(l)] == char]
                if len(matching) == 0:
                    break
            if len(matching) > 0:
                total += len(min(matching, key=len))
                # print(line, total)
                break
    return total

    pass

def partTwo(input: TextIOWrapper):
    total = 0
    code = ""
    for line in input:
        code += line.strip()
    part = ""
    for i in range(len(code.strip())):
        part += code[i]
        match = True
        copy = [l for l in part]
        for c in range(len(code.strip())-i):
            char = code[c+i]
            cmd = copy[(c+i)%len(copy)]
            if char == "?" or char == cmd:
                continue
            if cmd == "?":
                copy[(c+i)%len(copy)] = char
            else:
                match = False
                break
        if match:
            total += len(part)
            print(part, total)
            break
    return total
    pass