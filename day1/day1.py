with open("day1/input.txt", "r") as file:
    numbers = {}
    for line in file:
        line = line.strip()
        if line in numbers:
            numbers[line] = numbers[line]+1
        else:
            numbers[line] = 1
    nums = [(count, num) for num, count in numbers.items()]
    nums = sorted(nums)
    print(nums[0][1], nums[1][1], nums[2][1], int(nums[0][1])*int(nums[1][1])*int(nums[2][1]))
from io import TextIOWrapper

def partOne(input: TextIOWrapper):
    numbers = {}
    for line in input:
        line = line.strip()
        if line in numbers:
            numbers[line] = numbers[line]+1
        else:
            numbers[line] = 1
    nums = [(count, num) for num, count in numbers.items()]
    nums = sorted(nums, reverse=True)
    print(nums[0][1], nums[1][1], nums[2][1], int(nums[0][1])*int(nums[1][1])*int(nums[2][1]))
    return int(nums[0][1])*int(nums[1][1])*int(nums[2][1])

def partTwo(input: TextIOWrapper):
    numbers = {}
    for line in input:
        line = line.strip()
        if line in numbers:
            numbers[line] = numbers[line]+1
        else:
            numbers[line] = 1
    nums = [(count, num) for num, count in numbers.items()]
    nums = sorted(nums)
    print(nums[0][1], nums[1][1], nums[2][1], int(nums[0][1])*int(nums[1][1])*int(nums[2][1]))
    return int(nums[0][1])*int(nums[1][1])*int(nums[2][1])