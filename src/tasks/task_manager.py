def display_tasks(task_list):
    # """Displays the list of tasks."""
    # print(f"\nDisplaying all tasks is not yet implemented")
    print('Current To-Do List : ')

    for index, task in enumerate(task_list, start=1) :
        print(f'{index} . {task}')

def filter_tasks(task_list, keyword):
    # """Placeholder for filtering tasks (students will implement)."""
    # print(f"\nFiltering for '{keyword}' is not yet implemented.")
    filtered_task = [task for task in task_list if keyword.lower() in task.lower()]
    display_tasks(filtered_task)

def task_generator(task_list, keyword):
    # """Placeholder for generator-based filtering (students will implement)."""
    # print(f"\nLazy evaluation for '{keyword}' is not yet implemented.")
    return(task for task in task_list if keyword.lower() in task.lower())
