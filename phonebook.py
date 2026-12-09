# Phone book using dictionary and functions
phonebook = {}

def add_contact():
    name = input("Enter name: ").strip()
    number = input("Enter phone number: ").strip()
    if name == "" or number == "":
        print("Name and number cannot be empty.")
    elif not number.isdigit():
        print("Phone number must contain digits only.")
    elif name in phonebook:
        print("Contact already exists. Use update to change the number.")
    else:
        phonebook[name] = number
        print("Contact added.")

def search_contact():
    name = input("Enter name to search: ").strip()
    if name in phonebook:
        print(name, ":", phonebook[name])
    else:
        print("Contact not found.")

def update_contact():
    name = input("Enter name to update: ").strip()
    if name in phonebook:
        number = input("Enter new number: ").strip()
        if number.isdigit():
            phonebook[name] = number
            print("Number updated.")
        else:
            print("Phone number must contain digits only.")
    else:
        print("Contact not found.")

def delete_contact():
    name = input("Enter name to delete: ").strip()
    if name in phonebook:
        del phonebook[name]
        print("Contact deleted.")
    else:
        print("Contact not found.")

while True:
    print("\n--- Phone Book ---")
    print("1. Add contact")
    print("2. Search contact")
    print("3. Update number")
    print("4. Delete contact")
    print("5. Exit")
    choice = input("Enter your choice (1-5): ").strip()

    if choice == "1":
        add_contact()
    elif choice == "2":
        search_contact()
    elif choice == "3":
        update_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Try again.")
