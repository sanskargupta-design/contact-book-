


FILE_NAME = "contacts.txt"


# Load contacts from TXT file
def load_contacts():
    contacts = []

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                line = line.strip()

                if "|" in line:
                    name, phone = line.split("|", 1)
                    contacts.append((name, phone))

    except FileNotFoundError:
        pass

    return contacts


# Save contacts to TXT file
def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        for name, phone in contacts:
            file.write(name + "|" + phone + "\n")


# Add Contact
def add_contact():
    contacts = load_contacts()

    name = input("Enter contact name: ").strip()
    phone = input("Enter phone number: ").strip()

    if not name or not phone:
        print("Name and phone cannot be empty!")
        return

    if "|" in name or "|" in phone:
        print("Please do not use | in name or phone!")
        return

    for old_name, old_phone in contacts:
        if old_name.lower() == name.lower():
            print("Contact already exists!")
            return

    contacts.append((name, phone))
    save_contacts(contacts)

    print("Contact added successfully!")


# View All Contacts
def view_contacts():
    contacts = load_contacts()

    if not contacts:
        print("No contacts found!")
        return

    print("\n===== ALL CONTACTS =====")

    for number, (name, phone) in enumerate(contacts, start=1):
        print(f"{number}. Name: {name} | Phone: {phone}")


# Search Contact
def search_contact():
    contacts = load_contacts()

    search_name = input("Enter name to search: ").strip().lower()

    for name, phone in contacts:
        if name.lower() == search_name:
            print("\nContact Found!")
            print("Name:", name)
            print("Phone:", phone)
            return

    print("Contact not found!")


# Update Contact
def update_contact():
    contacts = load_contacts()

    name = input("Enter the name of contact to update: ").strip().lower()

    for index, (old_name, old_phone) in enumerate(contacts):
        if old_name.lower() == name:

            print("Current name:", old_name)
            print("Current phone:", old_phone)

            new_name = input("Enter new name (press Enter to keep old): ").strip()
            new_phone = input("Enter new phone (press Enter to keep old): ").strip()

            if not new_name:
                new_name = old_name

            if not new_phone:
                new_phone = old_phone

            if "|" in new_name or "|" in new_phone:
                print("Please do not use | in name or phone!")
                return

            for i, (existing_name, existing_phone) in enumerate(contacts):
                if i != index and existing_name.lower() == new_name.lower():
                    print("Another contact already has this name!")
                    return

            contacts[index] = (new_name, new_phone)
            save_contacts(contacts)

            print("Contact updated successfully!")
            return

    print("Contact not found!")


# Delete Contact
def delete_contact():
    contacts = load_contacts()

    name = input("Enter the name of contact to delete: ").strip().lower()

    for index, (old_name, old_phone) in enumerate(contacts):
        if old_name.lower() == name:

            confirm = input(
                f"Are you sure you want to delete {old_name}? (y/n): "
            ).strip().lower()

            if confirm == "y":
                contacts.pop(index)
                save_contacts(contacts)
                print("Contact deleted successfully!")
            else:
                print("Deletion cancelled!")

            return

    print("Contact not found!")


# Main Menu
def main():
    while True:
        print("\n========== CONTACT BOOK ==========")
        print("1. Add Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_contact()

        elif choice == "2":
            view_contacts()

        elif choice == "3":
            search_contact()

        elif choice == "4":
            update_contact()

        elif choice == "5":
            delete_contact()

        elif choice == "6":
            print("Thank you for using Contact Book!")
            break

        else:
            print("Invalid choice! Please select 1-6.")


if __name__ == "__main__":
    main()
