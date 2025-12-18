class Task:
    def __init__(self, task_id: int, title: str, description: str):
        self.id = task_id
        self.title = title
        self.description = description
        self.completed = False

    def __str__(self):
        status = "✅" if self.completed else "❌"
        return f"[{self.id}] {self.title} - {status}"
