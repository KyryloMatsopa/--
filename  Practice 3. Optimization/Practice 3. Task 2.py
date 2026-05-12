import itertools
import math


def calculate_distance(coord1, coord2):
    """
    Euclidean distance between two points.
    """
    result = math.sqrt(
        (coord1[0] - coord2[0]) ** 2 +
        (coord1[1] - coord2[1]) ** 2
    )
    return result


def route_distance(depot, route):
    """
    Calculate total distance of a single route.
    """
    if not route:
        return 0

    distance = calculate_distance(depot, route[0])

    for i in range(len(route) - 1):
        distance += calculate_distance(route[i], route[i + 1])

    distance += calculate_distance(route[-1], depot)

    return distance


def optimize_vrp(depot, customers, vehicle_capacity, num_vehicles):
    """
    Brute-force VRP solver.
    """

    best_routes = None
    min_total_distance = float("inf")

    customer_indices = list(range(len(customers)))

    # Generate all permutations of customers
    for perm in itertools.permutations(customer_indices):

        routes = [[] for _ in range(num_vehicles)]
        capacities = [vehicle_capacity] * num_vehicles

        vehicle_id = 0

        valid = True

        # Assign customers to vehicles greedily within permutation
        for idx in perm:
            demand = customers[idx][2]

            assigned = False

            for v in range(num_vehicles):
                if capacities[v] >= demand:
                    routes[v].append(customers[idx][:2])
                    capacities[v] -= demand
                    assigned = True
                    break

            if not assigned:
                valid = False
                break

        if not valid:
            continue

        # compute total distance
        total_distance = 0

        for r in routes:
            total_distance += route_distance(depot, r)

        # update best solution
        if total_distance < min_total_distance:
            min_total_distance = total_distance
            best_routes = routes

    return best_routes, min_total_distance


# Example usage:
depot_location = (0, 0)

customer_locations = [
    (1, 3, 1),
    (3, 5, 1),
    (4, 8, 1),
    (9, 6, 1),
    (7, 1, 1)
]

capacity_per_vehicle = 3
number_of_vehicles = 2

optimized_routes, total_distance = optimize_vrp(
    depot_location,
    customer_locations,
    capacity_per_vehicle,
    number_of_vehicles
)

print("Routes:", optimized_routes)
print("Total distance:", total_distance)