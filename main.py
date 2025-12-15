class TodoList:
    def __init__(self, tasks=None):
        self.tasks = tasks if tasks is not None else []

    def add_task(self, task):
        self.tasks.append({"task": task, "completed": False})

    def complete_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index]['completed'] = True

    def __str__(self):
        result = []
        for i, t in enumerate(self.tasks):
            status = "✓" if t["completed"] else "✗"
            result.append(f"{i}. {t['task']} [{status}]")
        return "\n".join(result)


todo = TodoList()
todo.add_task("Learn Python")
todo.add_task("Do homework")
todo.add_task("Go to gym")
todo.complete_task(1)
print(todo)
