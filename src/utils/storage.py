def save_tasks(tasks, filename='tasks.json'):
    import json
    with open(filename, 'w') as f:
        json.dump([task.__dict__ for task in tasks], f)

def load_tasks(filename='tasks.json'):
    import json
    try:
        with open(filename, 'r') as f:
            tasks_data = json.load(f)
            return [Task(**task_data) for task_data in tasks_data]
    except FileNotFoundError:
        return []