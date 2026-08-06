from prettytable import PrettyTable

table = PrettyTable()

table.field_names = ["Title", "Description", "Created_by"]

table.add_row(["Hi", "Test", "Me"])
print(table)


# =============
# DATA STORAGE
# =============


current_user: None



# in this code we have a memory storage for inventory items

inventory = []

def normalize_name(name: str) -> str;

    return name.strip().lower()

def find_item(name: str):

    search_name = normalize_name(name)
    for item in inventory:
        if normalize_name(item("Name Item"))
