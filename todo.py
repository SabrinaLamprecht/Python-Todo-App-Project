# Todo List application

# Empty task list - Global list to store tasks created by the user.
tasks = []

# Function to display menu options.
def display_menu():
    print("--- Todo List Menu ---")
    print("1. Add Task")
    print("2. View Task")
    print ("3. Remove Task")
    print("4. Exit")
    
# Function to add a task to the list.
def add_task():
    try:
    # Prompts the user to enter a new task.
        new_task = input("\nEnter a task: ")
        #This will raise a ValueError if the input is empty
        if not new_task:
            raise ValueError("Task cannot be empty.")
        # This will raise an error if the input is invalid. 
    except ValueError as e:
        print(f"\n{e}\n")
    else:       
    # Appends the new task to the global tasks list.
        tasks.append(new_task)
        print (f"\nTask '{new_task}' added successfully.\n")
    finally: 
        # This will always execute, returning the user to the main menu.
        print("Returning to main menu\n")
    
# Function to view all tasks in the list.
def view_tasks():
    # This is a simple check to see if the tasks list is empty.
    if not tasks:
        print("\nNo tasks in the list.\n")
       
    else:
         # This will print the talks with numbering.
        print("Your tasks:")
        # This ensures that the tasks are numbered starting from 1.
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")
           # Print a newline for better readability 
        print()  
                     
# Function to remove a task from the list.
def remove_task():
    # This will execute if the tasks list is empty.
    if not tasks:
        print("\nNo tasks to remove.\n")
        return
    # This will print the tasks with numbering.
    print("\nYour tasks: ")
    for i in range(len(tasks)):
        print(f"{i + 1}. {tasks[i]}")
        
    try: 
        # This will prompt the user to enter the number of the task they want to remove.
        choice = int(input("Which task do you want to remove?"))
        # This will remove the task from the list. The choice is adjusted by -1 to match the list index.
        removed = tasks.pop(choice - 1)
        # This will raise a ValueError if the input is not a number.
    except ValueError:
        print("\nPlease enter a valid number.\n")
        # This will raise an IndexError if the input number is out of range.
    except IndexError:
        print("\nThat task number does not exist. Please try again.\n")
        # This will execute if the task is removed successfully.
    else:
        print(f"\nTask '{removed}' removed successfully.\n")
        # This will always execute, returning the user to the main menu.
    finally: 
        print("Returning to main menu\n")
    
# Main function (start of program) - This will create an infinite loop until the user decides to exit.
def main():
    # This will print a welcome message to the user - only when the program first starts.
    print("Welcome to the Todo List Application!")
    
    while True:
        # This will display the menu options to the user.
        display_menu()
        # This will prompt the user to choose an option from the menu.
        choice = input("Choose an option (1-4): ")
        # This will call the appropriate function based on the user's choice.
        if choice == '1':
            add_task()
        elif choice == '2':
            view_tasks()
        elif choice == '3':
            remove_task()
        elif choice == '4':
            # This will exit the program.
            print("Exiting the program. Goodbye!")
            break
        else:
            # This will execute if the user enters an invalid choice.
            print("Invalid choice. Please try again.")

# Program entry point - This will ensure that the main function is called when the script is run directly.
main()
    
    
