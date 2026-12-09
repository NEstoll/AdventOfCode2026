from io import TextIOWrapper

def partOne(input: TextIOWrapper):
    seed = input.readline().split(":")[1].strip()
    start = int(input.readline().split(":")[1].strip())
    length = int(input.readline().split(":")[1].strip())
    n = 0
    while len(seed) < start+length-1:
        add = "".join(reversed(seed[n:n+n+1]))
        seed = seed + add
        n += 1
    return seed[start-1:start+length-1]
    pass

def partTwo(input: TextIOWrapper):
    seed = input.readline().split(":")[1].strip()
    start = int(input.readline().split(":")[1].strip()) + 100000000000000
    length = int(input.readline().split(":")[1].strip())
    size = len(seed)
    n = 0
    while size < start+length-1:
        n += 1
        size += n
    print(n, "passes needed")
    password = [start+x-1 for x in range(0, length)]
    while n > 0:
        size -= n
        for i in range(len(password)):
            curr = password[i]
            if curr >= size:
                password[i] = 2*n - (curr - size) - 2
        n -= 1
    print(password)
    return "".join([seed[x] for x in password])



    pass