from datetime import datetime
import os
import json

file_name = "notes.json"

def load_notes():
    if os.path.exists(file_name):
        try:
           with open(file_name, "r") as f:
            return json.load(f)
        except :
            return []
    return []  

def save_notes(notes):
    with open(file_name, "w") as f:
        json.dump(notes, f, indent=4)

def add_note():
    note = input("Enter your note: ")
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    notes = load_notes()
    notes.append({"text": note, "time": time})
    save_notes(notes)

    print("Note saved")

def show_notes():
    notes = load_notes()
    if not notes:
        print("No notes found")
        return

    print("\n--- Your Notes ---")
    for i, n in enumerate(notes, start=1):
        print(f"{i}. {n['text']} ({n['time']})")

def delete_note():
    notes = load_notes()

    if not notes:
        print("No notes to delete!")
        return

    print("\n--- Your Notes ---")
    for i, n in enumerate(notes, start=1):
        print(f"{i}. {n['text']} ({n['time']})")

    num = input("Enter note number to delete: ")

    if not num.strip().isdigit():
        print("Invalid input! Please enter a number.")
        return

    num = int(num)

    if num < 1 or num > len(notes):
        print("Invalid number! Try again.")
        return

    deleted = notes.pop(num - 1)
    save_notes(notes)

    print(f"Deleted: {deleted['text']}")
  
    
def search_notes():
    notes = load_notes()

    if not notes:
        print("No Notes to search , Add some notes first")
        return
    
    query = input("search query :").lower()
    results = [n for n in notes if query in n ["text"].lower()]
    if not results:
        print("No Matching notes found , try again!")
        return
    print("\n--- Search Results ---")
    for i,n in enumerate (results , start=1):
        print(f"{i}. {n['text']} ({n['time']})")


def main():
    while True:
        print("1. Add note")
        print("2. Show notes")
        print("3. Delete note")
        print("4. Search notes")
        print("5. Exit")


        choice = input("Choose: ")

        if choice == "1": 
            add_note()

        elif choice == "2":
            show_notes()

        elif choice == "3":
            delete_note()

        elif choice == "4":
            search_notes()

        elif choice == "5":
            print("Goodbye")
            break  
        else:
            print("Invalid choice, try again")

if __name__ == "__main__":
    main()
