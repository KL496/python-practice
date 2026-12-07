message = input()
key = int(input())

encrypted = ""

for letter in message:
    if letter == " ":
        encrypted += " "
    else:
        position = ord(letter) - ord("A")
        new_position = (position + key) % 26
        new_letter = chr(new_position + ord("A"))
        encrypted += new_letter

print(encrypted)
