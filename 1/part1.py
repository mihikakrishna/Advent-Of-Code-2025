MINPOS = 0
MAXPOS = 99
STARTPOS = 50
curPos = STARTPOS
answer = 0

with open("input.txt") as file:
    for line in file:
        direction, amount = line[0], int(line[1:])
        amount = -amount if direction == "L" else amount
        curPos = (curPos + amount) % (MAXPOS - MINPOS + 1)
        answer += (curPos == 0)

print(answer)



