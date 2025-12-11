MINPOS = 0
MAXPOS = 99
STARTPOS = 50
curPos = STARTPOS
answer = 0

with open("input.txt") as file:
    for line in file:
        direction, amount = line[0], int(line[1:])
        dx = -1 if direction == "L" else 1

        # i got lazy thinking of a clean + smart way
        for i in range(amount):
            curPos = curPos + dx

            if curPos > MAXPOS:
                curPos = MINPOS
            if curPos < MINPOS:
                curPos = MAXPOS

            answer += 1 if curPos == 0 else 0

print(answer)



