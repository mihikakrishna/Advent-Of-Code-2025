ans = 0
with open("input.txt") as file:
    lines = file.readline().split(",")
    for line in lines:
        start, end = line.split("-")
        start, end = int(start), int(end)

        for i in range(start, end + 1):
            str_i = str(i)
            str_i_len = len(str(i))
            if str_i_len % 2:
                continue
            repeated_form = str_i[0 : str_i_len // 2] + str_i[0 : str_i_len // 2]
            ans += int(repeated_form) if str_i == repeated_form else 0
print(ans)