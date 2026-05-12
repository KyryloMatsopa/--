def schedule_tasks(tasks, resources, deadline):
    """
    Greedy scheduling of tasks to resources.
    """

    # initialization
    assigned_tasks = {r: [] for r in resources}
    task_times = {}
    resource_capacity = resources.copy()

    current_time = 0.0

    # Sort tasks by duration (greedy: shortest job first)
    tasks_sorted = sorted(tasks, key=lambda x: x[1])

    for task_name, duration, requirements in tasks_sorted:

        assigned = False

        # Try to assign task to a resource
        for resource in sorted(resource_capacity, key=lambda r: resource_capacity[r], reverse=True):

            # check if resource satisfies requirement
            if resource in requirements and resource_capacity[resource] >= requirements[resource]:

                # assign task
                assigned_tasks[resource].append(task_name)

                # update capacity
                resource_capacity[resource] -= requirements[resource]

                # update time
                current_time += duration
                task_times[task_name] = current_time

                assigned = True
                break

        # if not assigned, delay (extend schedule)
        if not assigned:
            current_time += duration
            task_times[task_name] = current_time

    # ensure deadline handling
    if current_time > deadline:
        print("Warning: Deadline exceeded!")

    # merge results
    result = {**assigned_tasks, **task_times}

    return result


# Example usage:
tasks_list = [
    ('TaskA', 4.5, {'Resource1': 2, 'Resource2': 1}),
    ('TaskB', 7.2, {'Resource2': 3}),
    ('TaskC', 5.0, {'Resource1': 1})
]

resources_dict = {'Resource1': 10, 'Resource2': 15}

deadline_time = 12.0

result = schedule_tasks(tasks_list, resources_dict, deadline_time)
print(result)