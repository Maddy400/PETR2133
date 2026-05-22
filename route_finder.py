import math

#Set function to calculate the distance between two different locations
def calculate_distance(point1, point2):
    return math.sqrt(
        (point1[0] - point2[0]) ** 2 + (point1[1] - point2[1]) ** 2
    )

#Set function do decide the best route
def optimised_route(location):
    depot = location[0]
    unvisited = location[1:]
    current_location = depot
    route = [depot]
    total_distance = 0

#Loop until all locations have been selected
    while unvisited:
        nearest_location = None
        shortest_distance = float('inf')

        for location in unvisited:
            distance = calculate_distance(current_location, location)

            if distance < shortest_distance:
                shortest_distance = distance
                nearest_location = location

        route.append(nearest_location)
        total_distance += shortest_distance
        current_location = nearest_location
        unvisited.remove(nearest_location)

    total_distance += calculate_distance(current_location, depot)

    route.append(depot)
    return route, total_distance
        

#Test Data
location = [
    (0,0),
    (5,9),
    (1,2),
    (3,5),
    (4,8),
    (6,7)
]

route, distance = optimised_route(location)

print("Optimised Route: ")
for point in route:
    print(point)

print ("Total distance: ", round(distance, 2))