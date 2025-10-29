def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

def add_contact(args, contacts):
    if len(args) != 2:
        return "Error: Please provide name and phone. Usage: add <name> <phone>"
    name, phone = args
    contacts[name] = phone
    return f"Contact '{name}' added."

def change_contact(args, contacts):
    if len(args) != 2:
        return "Error: Please provide name and phone. Usage: change <name> <phone>"
    name, phone = args
    if name in contacts:
        contacts[name] = phone
        return f"Contact '{name}' updated."
    else:
        return f"Contact '{name}' not found."
    
def show_phone(args, contacts):
    if len(args) != 1:
        return "Error: Please provide contact name. Usage: phone <name>"
    name = args[0]
    if name in contacts:
        return f"{name}: {contacts[name]}"
    else:
        return f"Contact '{name}' not found."

def show_all_contacts(contacts):
    if not contacts:
        return "No contacts found."
    return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())

def main():
    contacts = {}
    print("Welcome to the assistant bot!\nType 'help' for available commands.")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "help":
            print("Available commands:\n"
                  "add <name> <phone> - Add a new contact\n"
                  "change <name> <phone> - Change an existing contact's phone number\n"
                  "phone <name> - Show the phone number of a contact\n"
                  "all - Show all contacts\n"
                  "help - Show this help message\n"
                  "close/exit - Exit the program")
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all_contacts(contacts))
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()