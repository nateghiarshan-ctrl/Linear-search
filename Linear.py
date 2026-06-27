present = [102, 118, 125, 140, 151, 169]

student = int(input("Enter a student number: "))

def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

result = linear_search(present, student)

if result != -1:
    print("Student present")

else:
    print("Student absent")


team = [2, 4, 5, 7, 8, 10, 11, 14, 16]

player = int(input("Enter a player number: "))

def searchplayer(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1


result = searchplayer(team, player)

if result != -1:
    print("player found at index:", result)
else:
    print("player not found")