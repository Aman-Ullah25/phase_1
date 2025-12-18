from models import Task

class TodoService:
    def __init__(self):
        self.tasks = []
        self.next_id = 1

    def add_task(self, title, description):
        task = Task(self.next_id, title, description)
        self.tasks.append(task)
        self.next_id += 1
        return task

    def list_tasks(self):
        return self.tasks

    def update_task(self, task_id, title, description):
        task = self.get_task(task_id)
        if task:
            task.title = title
            task.description = description
            return True
        return False

    def delete_task(self, task_id):
        task = self.get_task(task_id)
        if task:
            self.tasks.remove(task)
            return True
        return False

    def toggle_complete(self, task_id):
        task = self.get_task(task_id)
        if task:
            task.completed = not task.completed
            return True
        return False

    def get_task(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
