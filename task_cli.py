import sys

from task_service import (
    add_task,
    update_task,
    delete_task,
    mark_in_progress,
    mark_done,
    list_tasks
)

def main():
    args = sys.argv

    if len(args) < 2:
        print("Usage: task-cli <command>")
        return
    
    command = args[1]

    if command == "add":
        description = " ".join(args[2:])
        add_task(description)
   
    elif command == "update":
        task_id = int(args[2])
        new_description = " ".join(args[3:])
        update_task(task_id, new_description)

    elif command == "delete":
        task_id = int(args[2])
        delete_task(task_id)

    elif command == "mark-in-progress":
        task_id = int(args[2])
        mark_in_progress(task_id)

    elif command == "mark-done":
        task_id = int(args[2])
        mark_done(task_id)  
    elif command == "list":
        if len(args) == 2:
            list_tasks()
        else:
            list_tasks(args[2])
    else:
        print("Unknown command")  

if __name__ == "__main__":    main()  


