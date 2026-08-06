Activity: Inventory I/O System (CRUD)

Python Fundamentals — Functions, Exceptions, and Libraries

Create a simple inventory input/output (I/O) system that manages stock records using full CRUD functionality: Create, Retrieve, Update, and Delete.

The program should continuously display a menu and ask the user to choose an option, repeating until the user selects Exit.

Rules

•        The program must run in a loop, showing the menu below and asking for a choice each time, until the user selects 6 (Exit).

•        Each inventory item has three attributes: Name, Price, and Stock.

•        Store all items in memory for the duration of the program (e.g. a list of dictionaries).

•        Option 1 — List item (Retrieve): display every item currently in the inventory using PrettyTable. Design the table's look as you want, but it must clearly show each item's Name, Price, and Stock.

•        Option 2 — New item (Create): ask for a Name, Price, and Stock, then add it to the inventory. Do not allow two items with the same name.

•        Option 3 — Update item: ask which item to update (by Name), then let the user change its Price.

•        Option 4 — Stock item: ask which item to update (by Name) and a quantity to add or remove, then adjust that item's Stock accordingly. Stock should never go below 0.

•        Option 5 — Delete item: ask which item to remove (by Name) and delete it from the inventory if it exists.

•        Option 6 — Exit: ends the loop and terminates the program.

•        Handle invalid input gracefully using exceptions — an invalid menu choice, a non-numeric Price/Stock entry, or referencing an item that doesn't exist should never crash the program.

•        Checking item names should be case-insensitive and space-insensitive ("Pencil", " pencil ", and "PENCIL" should all refer to the same item).

Menu Options

Option

	

Action




1

	

List item




2

	

New item




3

	

Update item




4

	

Stock item




5

	

Delete item




6

	

Exit

What You Need to Build

inventory = []

 

def show_menu():

    print("1. List item")

    print("2. New item")

    print("3. Update item")

    print("4. Stock item")

    print("5. Delete item")

    print("6. Exit")

 

while True:

    show_menu()

    choice = input("Choose an option: ").strip()

 

    # Logic here....

 

    if choice == "6":

        break

Helpful Hints

•        Represent each item as a dictionary, e.g. {"name": "Pencil", "price": 5.0, "stock": 100}, and keep all items in a single list.

•        Install PrettyTable inside your activated venv: pip install prettytable, then from prettytable import PrettyTable.

•        Write a separate function for each menu option (list_items(), new_item(), update_item(), stock_item(), delete_item()) to keep your main loop clean and readable.

•        Wrap Price/Stock input conversions (e.g. float(), int()) in try/except ValueError so the program doesn't crash on bad input.

•        Use .strip() and .lower() whenever comparing item names typed by the user, the same way you would when checking a file extension.

•        A while True loop with an if choice == "6": break is the cleanest way to keep asking for input until the user exits.

How to Test It

Run python Surname_FirstName_WHouse.py and walk through the actions below in order, confirming the result each time.

Action

	

Steps

	

Expected Result




Add item

	

Choose 2 → Name: "Pencil", Price: 5, Stock: 100

	

Pencil is added to the inventory




List items

	

Choose 1

	

PrettyTable shows Pencil — 5 — 100




Update item

	

Choose 3 → Name: "Pencil", New Price: 7

	

Pencil's price becomes 7




Stock item (add)

	

Choose 4 → Name: "Pencil", Quantity: +50

	

Pencil's stock becomes 150




Stock item (remove)

	

Choose 4 → Name: "Pencil", Quantity: -30

	

Pencil's stock becomes 120




Delete item

	

Choose 5 → Name: "Pencil"

	

Pencil no longer appears in the list




Invalid menu choice

	

Enter "9" at the menu

	

Program shows an error message and asks again — does not crash




Invalid price/stock input

	

Enter "abc" when asked for Price or Stock

	

Program shows an error message and does not crash




Update/Delete missing item

	

Choose 3 or 5 → Name: "Eraser" (never added)

	

"Item not found" message is shown — program does not crash




Case/space handling

	

Choose 3 → Name: " PENCIL "

	

Still matches the existing Pencil entry

Be sure to test every menu option, try different letter casing and extra spaces in item names, and confirm invalid input never crashes the program.

File Naming

Save/submit the file as:

Surname_FirstName_WHouse.py

(Replace with the student's actual surname and first name.)