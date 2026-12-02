with open(r"day2\input.txt", "r", encoding="utf-8") as file:
    input = list(file.read())

def calc():
    total_dist = 0
    current_pos = 0
    for move in input:
        destination = waypoints.index(move)
        movement = (destination - current_pos) % 6 or 6
        total_dist += movement
        current_pos = destination
    print(total_dist)

waypoints = "roygbv"
calc()

# moving to same colour will always be max then moving to previous colour

waypoints = "rvbgyo"
input = sorted(input, key=waypoints.index)
calc()