
with open("C:/git/AdventOfCode_2026/Day_01/PuzzleInput.txt") as f:
    txt = f.readlines()

#txt = ""
occurrences = {}
first = second = third = (0,0)

for n in txt:
    n=n[:-1]
    if n in occurrences:
        count = occurrences[n]
        occurrences[n] = count + 1
    else:
        occurrences[n] = 1

for x in occurrences.keys():
    if occurrences[x] > first[1]:
        second = first
        third = second
        first = (x, occurrences[x])

    elif occurrences[x] > second[1]:
        third = second
        second = (x, occurrences[x])

    elif occurrences[x] > third[1]:
        third = (x, occurrences[x])

    else:
        pass

result = int(first[0])*int(second[0])*int(third[0])

print(first, second, third)
print(result)
