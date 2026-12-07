message = input()
k1 = int(input())
k2 = int(input())
k3 = int(input())

keys = [k1, k2, k3]
encrypted = ""
count = 0

for letter in message:
    if letter.isupper():
        position = ord(letter) - ord("A")
        new_position = (position + keys[count % 3]) % 26
        encrypted += chr(new_position + ord("A"))
        count += 1

    elif letter.islower():
        position = ord(letter) - ord("a")
        new_position = (position + keys[count % 3]) % 26
        encrypted += chr(new_position + ord("a"))
        count += 1

    else:
        encrypted += letter

print(encrypted)