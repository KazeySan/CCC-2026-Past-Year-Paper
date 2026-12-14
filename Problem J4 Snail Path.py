
#Problem J4 Snail Path
#WOI COME BACK AND IMPROVE THE CODE LAH
#NEEDS TO BE MORE EFFICIENT AND SIMPLE, AVOID REPEATED CHECKS
#do the check one time when you read the letter. then you
# should know what to do for each of the 'n' times you need to do that instruction.
M = int(input("Input number of movements: "))
(x, y) = (0, 0)
T = 0
slimed = {(x,y)}

def squares():
    global x, y, T, slimed
    for _ in range(M):
        movements = input("Input direction and distance eg. N4: ")
        direction = movements[0].upper()
        distance = int(movements[1:])
        for _ in range(distance):
            if direction == "N":
                y += 1
            elif direction == "S":
                y -= 1
            elif direction == "E":
                x += 1
            elif direction == "W":
                x -= 1
            position = (x, y)
            if position in slimed:
                T+=1
            else:
                slimed.add(position)
    print(T)
squares()



