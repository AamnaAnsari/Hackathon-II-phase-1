import sys
from src.manager import TodoManager

def display_menu():
    """for displaying app menu"""
    print("\n" + "="*30)
    print("      TODO CLI APP")
    print("="*30)
    print("1. ➕ Add Task")
    print("2. 📋 View All Tasks")
    print("3. ✏️  Update Task")
    print("4. ❌ Delete Task")
    print("5. 🔄 Toggle Status (Flip)")
    print("6. ✅ Mark as Complete")      # Naya Option
    print("7. ⏳ Mark as Incomplete")    # Naya Option
    print("8. 🚪 Exit")
    print("="*30)

def main():
    manager = TodoManager()
    
    while True:
        display_menu()
        choice = input("\nSelect an option (1-8): ").strip()

        try:
            if choice == "1":
                title = input("Enter Task Title: ")
                desc = input("Enter Description: ")
                task = manager.add_task(title, desc)
                print(f"✔️ Task added successfully with ID: {task.id}")

            elif choice == "2":
                tasks = manager.get_all_tasks()
                if not tasks:
                    print("⚠️ No tasks found.")
                else:
                    print("\nYOUR TASKS:")
                    for t in tasks:
                        status = "[DONE]" if t.is_completed else "[PENDING]"
                        print(f"ID: {t.id} | {status} | {t.title}: {t.description}")

            # ... (Choice 3 and 4 same rahengi)
            elif choice == "3":
                task_id = int(input("Enter Task ID to update: "))
                new_title = input("Enter new title (leave blank to keep current): ")
                new_desc = input("Enter new description (leave blank to keep current): ")
                success = manager.update_task(task_id, title=new_title if new_title else None, description=new_desc if new_desc else None)
                if success: print("✔️ Task updated!")
                else: print("❌ Error: Task ID not found.")

            elif choice == "4":
                task_id = int(input("Enter Task ID to delete: "))
                if manager.delete_task(task_id): print("✔️ Task deleted!")
                else: print("❌ Error: Task ID not found.")

            elif choice == "5":
                task_id = int(input("Enter Task ID to toggle status: "))
                if manager.toggle_task_status(task_id):
                    print("✔️ Task status flipped!")
                else:
                    print("❌ Error: Task ID not found.")

            # --- NAYE METHODS YAHAN ADD HUYE HAIN ---
            elif choice == "6":
                task_id = int(input("Enter Task ID to mark COMPLETE: "))
                if manager.mark_as_completed(task_id):
                    print("✔️ Task marked as Completed! Well done.")
                else:
                    print("❌ Error: Task ID not found.")

            elif choice == "7":
                task_id = int(input("Enter Task ID to mark INCOMPLETE: "))
                if manager.mark_as_incomplete(task_id):
                    print("✔️ Task marked as Incomplete/Pending.")
                else:
                    print("❌ Error: Task ID not found.")

            elif choice == "8":
                print("👋 Thank you for using Todo CLI. Goodbye!")
                break

            else:
                print("⚠️ Invalid choice. Please select between 1-8.")

        except ValueError:
            print("❌ Error: Please enter a valid number for IDs.")
        except Exception as e:
            print(f"❌ An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()