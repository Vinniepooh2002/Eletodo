# A simple, persistent, console-based "Not-To-Do" list application.
# It helps you track habits and distractions to avoid.

# Define the filename for storing the list
FILENAME = "not_to_do.txt"

def load_items():
    """
    Loads items to avoid from the not_to_do.txt file.
    If the file doesn't exist, it returns an empty list.
    """
    try:
        with open(FILENAME, 'r') as file:
            # Read all lines and use strip() to remove the trailing newline character
            items = [line.strip() for line in file.readlines()]
    except FileNotFoundError:
        # If the file doesn't exist, the list is empty.
        return []
    return items

def save_items(items):
    """
    Saves the current list of items to avoid to the not_to_do.txt file.
    """
    with open(FILENAME, 'w') as file:
        for item in items:
            file.write(item + "\n")

def view_items(items):
    """
    Displays all items on the Not-To-Do list.
    """
    print("\n--- YOUR NOT-TO-DO LIST (Things to Avoid) ---")
    if not items:
        print("Your list is empty. You're free... for now.")
    else:
        # Enumerate provides an index (starting from 1) and the item
        for i, item in enumerate(items, 1):
            print(f"{i}. {item}")
    print("-------------------------------------------\n")

def add_item(items):
    """
    Prompts the user to enter a new item to avoid and adds it to the list.
    """
    item = input("Enter a new habit or distraction to avoid: ")
    if item: # Make sure the user entered something
        items.append(item)
        print(f"'{item}' added to your list. Stay strong!")
    else:
        print("The item cannot be empty.")

def remove_item(items):
    """
    Removes an item from the list, for example, if you've conquered a bad habit.
    """
    view_items(items) # Show the list first so the user knows what to remove
    
    if not items:
        return # Can't remove if the list is empty

    try:
        item_num_to_remove = int(input("Enter the number of the item you've conquered: "))
        
        # Check if the number is valid
        if 1 <= item_num_to_remove <= len(items):
            # Adjust for 0-based list index
            removed_item = items.pop(item_num_to_remove - 1)
            print(f"Item '{removed_item}' removed. Great job conquering it!")
        else:
            print("Invalid number. Please enter a number from the list.")
    except ValueError:
        # This block runs if the user enters something that is not a number
        print("Invalid input. Please enter a valid number.")

def main():
    """
    The main function to run the Not-To-Do list application.
    """
    # Load items from the file when the application starts
    items_to_avoid = load_items()

    while True:
        print("\n===== Not-To-Do List Menu =====")
        print("1. View things to avoid")
        print("2. Add something to avoid")
        print("3. Remove an item (you've conquered it!)")
        print("4. Exit")
        
        choice = input("Enter your choice (1-4): ")
        
        if choice == '1':
            view_items(items_to_avoid)
        elif choice == '2':
            add_item(items_to_avoid)
            # Save after adding
            save_items(items_to_avoid)
        elif choice == '3':
            remove_item(items_to_avoid)
            # Save after removing
            save_items(items_to_avoid)
        elif choice == '4':
            print("Exiting the application. Keep up the focus!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")

# This ensures the main() function runs only when the script is executed directly
if __name__ == "__main__":
    main()