import pulp


def optimize_inventory_management(
    demand,
    holding_cost,
    ordering_cost,
    initial_inventory,
    reorder_point
):
    """
    Linear Programming inventory optimization.
    """

    n = len(demand)

    # Create LP problem
    model = pulp.LpProblem("Inventory_Optimization", pulp.LpMinimize)

    # Decision variables
    inventory = [pulp.LpVariable(f"inv_{t}", lowBound=0) for t in range(n)]
    order_quantity = [pulp.LpVariable(f"order_{t}", lowBound=0) for t in range(n)]

    # Objective function: holding + ordering cost
    model += pulp.lpSum([
        holding_cost * inventory[t] + ordering_cost * order_quantity[t]
        for t in range(n)
    ])

    # Initial inventory constraint
    model += inventory[0] == initial_inventory + order_quantity[0] - demand[0]

    # Inventory balance constraints
    for t in range(1, n):
        model += inventory[t] == inventory[t - 1] + order_quantity[t] - demand[t]

    # Reorder point constraint
    for t in range(n):
        model += inventory[t] >= reorder_point

    # Solve LP
    model.solve()

    # Extract solution
    result = [pulp.value(inventory[t]) for t in range(n)]

    return result


# Example usage:
demand_forecast = [10, 20, 15, 25, 30]
holding_cost_per_period = 1.5
ordering_cost_per_order = 25.0
initial_inventory_level = 50
reorder_point_level = 50

optimal_inventory_levels = optimize_inventory_management(
    demand_forecast,
    holding_cost_per_period,
    ordering_cost_per_order,
    initial_inventory_level,
    reorder_point_level
)

print("Optimal Inventory Levels:", optimal_inventory_levels)