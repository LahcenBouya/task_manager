class Task:
    def __init__(self, title, description, due_date, status):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.status = status
    def display_task(self):
        print(f"{self.title}, {self.description} at {self.due_date} is {self.status}")
    def mark_as_task(self):
        self.status = "complete"


task1 = Task("review chinese", "practice reading and writing", "2025/10/3", "incomplete")
task1.display_task()
task1.mark_as_task()
task1.display_task()