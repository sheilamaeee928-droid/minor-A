from prettytable import PrettyTable



from datetime import datetime



# Classes

class User:
    def __init__(self, fullname, username, password):
        self.fullname = fullname
        self.username = username
        self.password = password


class Note:
    def __init__(self, title, description, owner):
        self.title = title
        self.description = description
        self.owner = owner

        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.created_at = now
        self.updated_at = now



# Storage

users = []
notes = []



# Functions
def register():
    print("\n===== REGISTER =====")

    fullname = input("Full Name: ").strip()
    username = input("Username: ").strip()

    if username == "":
        print("Username cannot be blank.")
        return None

    password = input("Password: ").strip()

    if password == "":
        print("Password cannot be blank.")
        return None

    confirm = input("Confirm Password: ").strip()

    if password != confirm:
        print("Passwords do not match.")
        return None

    for user in users:
        if user.username == username:
            print("Username already exists.")
            return None

    new_user = User(fullname, username, password)
    users.append(new_user)

    print("Registration Successful!")
    return new_user


def login():
    print("\n===== LOGIN =====")

    username = input("Username: ").strip()
    password = input("Password: ").strip()

    if username == "" or password == "":
        print("Username and Password cannot be blank.")
        return None

    for user in users:
        if user.username == username and user.password == password:
            print(f"Welcome, {user.fullname}!")
            return user

    print("Invalid Credentials.")
    return None


def get_user_notes(current_user):
    return [note for note in notes if note.owner == current_user.username]


def list_notes(current_user):
    user_notes = get_user_notes(current_user)

    if len(user_notes) == 0:
        print("\nNo notes found.")
        return

    table = PrettyTable()
    table.field_names = [
        "No",
        "Title",
        "Description",
        "Created At",
        "Updated At"
    ]

    for i, note in enumerate(user_notes, start=1):
        table.add_row([
            i,
            note.title,
            note.description,
            note.created_at,
            note.updated_at
        ])

    print(table)


def create_note(current_user):
    print("\n===== CREATE NOTE =====")

    title = input("Title: ")
    description = input("Description: ")

    note = Note(title, description, current_user.username)
    notes.append(note)

    print("Note created successfully.")


def update_note(current_user):
    user_notes = get_user_notes(current_user)

    if len(user_notes) == 0:
        print("No notes available.")
        return

    list_notes(current_user)

    try:
        number = int(input("Enter note number to update: "))

        if number < 1 or number > len(user_notes):
            print("Invalid note number.")
            return

        note = user_notes[number - 1]

        new_title = input("New Title (leave blank to keep): ")
        new_description = input("New Description (leave blank to keep): ")

        if new_title.strip() != "":
            note.title = new_title

        if new_description.strip() != "":
            note.description = new_description

        note.updated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        print("Note updated successfully.")

    except ValueError:
        print("Invalid input. Please enter a number.")


def delete_note(current_user):
    user_notes = get_user_notes(current_user)

    if len(user_notes) == 0:
        print("No notes available.")
        return

    list_notes(current_user)

    try:
        number = int(input("Enter note number to delete: "))

        if number < 1 or number > len(user_notes):
            print("Invalid note number.")
            return

        note = user_notes[number - 1]

        confirm = input("Are you sure? (Y/N): ").upper()

        if confirm == "Y":
            notes.remove(note)
            print("Note deleted successfully.")
        else:
            print("Deletion cancelled.")

    except ValueError:
        print("Invalid input. Please enter a number.")


# ----------------------------
# Main Program
# ----------------------------
current_user = None

while True:

    if current_user is None:

        print("\n========== MAIN MENU ==========")
        print("[0] Exit")
        print("[1] Login")
        print("[2] Register")

        try:
            choice = int(input("Choose: "))

            if choice == 0:
                print("Program Ended.")
                break

            elif choice == 1:
                user = login()
                if user:
                    current_user = user

            elif choice == 2:
                user = register()
                if user:
                    current_user = user

            else:
                print("Invalid menu choice.")

        except ValueError:
            print("Please enter a valid number.")

    else:

        print(f"\n===== USER MENU ({current_user.username}) =====")
        print("[0] Logout")
        print("[1] List Notes")
        print("[2] Create Note")
        print("[3] Update Note")
        print("[4] Delete Note")
        print("[5] Retrieve")

        try:
            choice = int(input("Choose: "))

            if choice == 0:
                current_user = None
                print("Logged out successfully.")

            elif choice == 1:
                list_notes(current_user)

            elif choice == 2:
                create_note(current_user)

            elif choice == 3:
                update_note(current_user)

            elif choice == 4:
                delete_note(current_user)

            else:
                print("Invalid menu choice.")

        except ValueError:
            print("Please enter a valid number.")