from operator import itemgetter

with open("C:/git/AdventOfCode_2026/Day_01/PuzzleInput.txt") as f:
    txt = f.readlines()

#txt = ""
occurrences = {}
first = second = third = (0,0)
lst = []

for n in txt:
    n = int(n.rstrip())
    if n in occurrences:
        count = occurrences[n]
        occurrences[n] = count + 1
    else:
        occurrences[n] = 1

for x in occurrences.keys():
    lst.append((x, occurrences[x]))

lst.sort(reverse=True,key=itemgetter(1))
result_part_1 = lst[0][0]*lst[1][0]*lst[2][0]

lst.sort(key=itemgetter(1))
result_part_2 = lst[0][0]*lst[1][0]*lst[2][0]

print("result part 1:", result_part_1)
print("result part 2:", result_part_2)