# <!-- 🟢 Mini Project 4: Contact Book (Phone Directory)
# 🎯 What this project will do:
# Add a contact
# View all contacts
# Search a contact by name
# Delete a contact
# Exit --

import json

try:
    with open("Contact Book.txt", "r") as f:
        contacts = json.load(f)
except:
    contacts = []

while True:
    print("--- Contact Book ---")
    print("1. Add contact")
    print("2. View contacts")
    print("3. Search contact")
    print("4. Delete contact")
    print("5. Exit")

    choice = int(input("Enter choice (1-5): "))

    if choice == 1:
        name = input("Enter name: ")
        phone = input("Enter phone number: ")

        contact = {
            "name": name,
            "phone": phone
        }

        contacts.append(contact)   # ✅ works because contacts is a list
        print("Contact added successfully!")

    elif choice == 2:
        print("contacts list: ")

        for i in range(len(contacts)):
            print(i + 1, contacts[i]["name"], "-", contacts[i]["phone"])

    elif choice == 3:
        search_name = input("Enter the name: ") .strip().lower()

        for contact in contacts:
            if contact["name"] == name:
                print(contact["name"] ,"-", contact["phone"])
        
        print("sucessfully")
 

    elif choice == 4:
        search_name = input("Enter the name: ") .strip().lower()

        for contact in contacts:
            if contact["name"] == name:
                contacts.remove(contact)
                print("Deleted sucessfully")
        
        print("Contact not found")

    elif choice == 5:
        print("Exiting...")
        break

    else:
        print("Invalid choice")

