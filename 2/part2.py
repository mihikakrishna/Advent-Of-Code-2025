from collections import defaultdict
def isValid(s):
    substrings = defaultdict(int)
    for l in range(len(s)):
        for r in range(l+1, len(s)+1, 1):
            substrings[s[l : r]] += 1
            if substrings[s[l : r]] >= 2 and s[l : r] * substrings[s[l : r]] == s:
                return False
    return True

def isValidSequence(s):
    return

ans = 0
with open("input.txt") as file:
    lines = file.readline().split(",")
    for line in lines:
        start, end = line.split("-")
        start, end = int(start), int(end)

        for i in range(start, end + 1):
            if isValid(str(i)):
                continue
            ans += i

print(ans)

