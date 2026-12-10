term = input()
result = ""
for i in range(len(term)):
    if term[i] == " ":
        if result != "":
            result += ", "
        result += str(i)
    
if result == "":
    print("no space found")
else:
    print(result)
