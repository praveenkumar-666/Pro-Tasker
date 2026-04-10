
from db_manager import add_task, view_tasks, delete_task, update_task_status

def main():
    while True:
        print("\n--- TASK MANAGER ---")
        print("1. Add Task | 2. View Tasks | 3. Delete Task | 4. Update Status | 5. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            desc = input("Description: ")
            date = input("Deadline (YYYY-MM-DD): ")
            print(add_task(desc, date))
            
        elif choice == '2':
            tasks = view_tasks()
            print("\n--- CURRENT TASKS ---")
            for row in tasks:
                print(f"ID: {row[0]} | {row[1]} | Due: {row[2]} | Status: {row[3]}")
                
        elif choice == '3':
            tid = input("ID to delete: ")
            print(delete_task(tid))
            
        elif choice == '4':
            tid = input("ID to update: ")
            stat = input("New status: ")
            print(update_task_status(tid, stat))
            
        elif choice == '5':
            print("Exiting...")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
