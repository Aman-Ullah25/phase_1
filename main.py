import sys
from typing import List, Optional

class TodoItem:
    """Represents a single item in the todo list."""
    def __init__(self, item_id: int, task: str):
        self.id = item_id
        self.task = task
        self.done = False

    def __str__(self) -> str:
        status = "✓" if self.done else " "
        return f"[{status}] {self.id}: {self.task}"

class TodoManager:
    """Manages the collection of todo items."""
    def __init__(self):
        self._items: List[TodoItem] = []
        self._next_id = 1

    def add_item(self, task: str) -> TodoItem:
        """Adds a new item to the todo list."""
        item = TodoItem(self._next_id, task)
        self._items.append(item)
        self._next_id += 1
        return item

    def mark_done(self, item_id: int) -> Optional[TodoItem]:
        """Marks a specific item as done."""
        for item in self._items:
            if item.id == item_id:
                item.done = True
                return item
        return None

    def list_items(self, show_done: bool = True) -> List[TodoItem]:
        """Lists all items, optionally hiding completed ones."""
        if show_done:
            return self._items
        return [item for item in self._items if not item.done]

class CommandParser:
    """Parses and executes user commands."""
    def __init__(self, manager: TodoManager):
        self._manager = manager

    def execute(self, command_str: str):
        """Parses the command string and executes the corresponding action."""
        command_str = command_str.strip()
        parts = command_str.split(" ", 1)
        command = parts[0].lower()
        args = parts[1] if len(parts) > 1 else ""

        if command == "add":
            self._add_command(args)
        elif command == "done":
            self._done_command(args)
        elif command == "list":
            self._list_command(args)
        elif command == "help":
            self._print_help()
        elif command == "quit":
            sys.exit(0)
        else:
            print(f"Error: Unknown command '{command}'. Type 'help' for instructions.")

    def _add_command(self, task: str):
        """Handles the 'add' command."""
        if not task:
            print("Error: The 'add' command requires a task description.")
            return
        item = self._manager.add_item(task)
        print(f"Added: '{item.task}'")

    def _done_command(self, item_id_str: str):
        """Handles the 'done' command."""
        try:
            item_id = int(item_id_str)
            item = self._manager.mark_done(item_id)
            if item:
                print(f"Completed: '{item.task}'")
            else:
                print(f"Error: No item found with ID {item_id}.")
        except ValueError:
            print("Error: The 'done' command requires a numeric item ID.")

    def _list_command(self, args: str):
        """Handles the 'list' command."""
        hide_done = "--hide-done" in args
        items = self._manager.list_items(show_done=not hide_done)
        if not items:
            print("The todo list is empty.")
            return
        for item in items:
            print(item)

    def _print_help(self):
        """Prints the help message."""
        print("\nAvailable commands:")
        print("  add <task>       - Add a new task to the list.")
        print("  done <item_id>   - Mark a task as completed.")
        print("  list [--hide-done] - Show all tasks. Optionally hide completed tasks.")
        print("  help             - Show this help message.")
        print("  quit             - Exit the application.\n")

def main():
    """Main function to run the todo application."""
    print("--- Console Todo Application ---")
    todo_manager = TodoManager()
    command_parser = CommandParser(todo_manager)
    command_parser._print_help()

    while True:
        try:
            command = input("> ")
            command_parser.execute(command)
        except (KeyboardInterrupt, EOFError):
            print("\nExiting.")
            sys.exit(0)

if __name__ == "__main__":
    main()
