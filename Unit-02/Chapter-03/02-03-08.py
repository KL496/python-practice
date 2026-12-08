line_1 = int(input())
line_2 = int(input())
line_3 = int(input())

if line_1 + line_2 < line_3 or line_2 + line_3 < line_1 or line_1 + line_3 < line_2:
    print("not a valid triangle")
else:
    print("valid triangle")
