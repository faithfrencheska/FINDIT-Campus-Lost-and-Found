import json
import os
from datetime import date

DATA_FILE = "findit_data.json"
items = []

def load_items():
    global items

    if not os.path.exists(DATA_FILE):
        items = []
        save_items()
        return

    try:
        with open(DATA_FILE, "r") as file:
            data = json.load(file)

        if isinstance(data, list):
            items = data
        else:
            items = []

    except (json.JSONDecodeError, OSError):
        print("Unable to read data. Starting with empty records.")
        items = []


def save_items():
    with open(DATA_FILE, "w") as file:
        json.dump(items, file, indent=4)
        

def get_next_id():
    highest = 0

    for item in items:
        if item["id"] > highest:
            highest = item["id"]

    return highest + 1
    

def get_text(message):
    while True:
        value = input(message).strip()

        if value:
            return value

        print("Input cannot be empty. Try again.")


def ask_id():
    while True:
        value = input("Enter item ID: ").strip()

        if value.isdigit() and int(value) > 0:
            return int(value)

        print("Enter a valid positive number.")


def add_item(status):
    print("\n===== ADD", status.upper(), "ITEM =====")

    name = get_text("Item name: ")
    category = get_text("Category: ")
    location = get_text("Location: ")

    record = {
        "id": get_next_id(),
        "name": name,
        "category": category,
        "location": location,
        "status": status,
        "date_added": str(date.today())
    }

    items.append(record)
    save_items()

    print("Item recorded and saved successfully!")
    

def view_items():
    print("\n===== ALL ITEMS =====")

    if len(items) == 0:
        print("No items recorded.")
        return

    for item in items:
        print("----------------------------")
        print("ID:", item["id"])
        print("Name:", item["name"])
        print("Category:", item["category"])
        print("Location:", item["location"])
        print("Status:", item["status"])
        print("Date Added:", item["date_added"])


def search_item():
    name = get_text("Enter item name to search: ").lower()
    found = False

    print("\n===== SEARCH RESULTS =====")

    for item in items:
        if name in item["name"].lower():
            print("ID:", item["id"])
            print("Name:", item["name"])
            print("Status:", item["status"])
            print("Location:", item["location"])
            found = True

    if not found:
        print("No matching item was found.")


def find_match():
    print("\n===== POSSIBLE MATCHES =====")
    matched = False

    for lost in items:
        for found in items:

            if (lost["status"] == "Lost"
                and found["status"] == "Found"
                and lost["name"].lower() == found["name"].lower()):

                print("Possible match:", lost["name"])
                print("Lost ID:", lost["id"])
                print("Found ID:", found["id"])
                print("Found at:", found["location"])

                matched = True

    if not matched:
        print("No matching items found.")


def find_by_id(item_id):
    for item in items:
        if item["id"] == item_id:
            return item

    return None


def update_item():
    print("\n===== UPDATE ITEM =====")
    view_items()

    if len(items) == 0:
        return

    item = find_by_id(ask_id())

    if item is None:
        print("Item ID not found.")
        return

    print("Press Enter to keep the current value.")

    name = input("New name (" + item["name"] + "): ").strip()
    category = input("New category (" + item["category"] + "): ").strip()
    location = input("New location (" + item["location"] + "): ").strip()

    if name:
        item["name"] = name

    if category:
        item["category"] = category

    if location:
        item["location"] = location

    save_items()

    print("Item updated successfully!")


def delete_item():
    print("\n===== DELETE ITEM =====")
    view_items()

    if len(items) == 0:
        return

    item = find_by_id(ask_id())

    if item is None:
        print("Item ID not found.")
        return

    confirm = input("Delete " + item["name"] + "? (y/n): ").lower()

    if confirm == "y":
        items.remove(item)
        save_items()
        print("Item deleted successfully!")
    else:
        print("Delete cancelled.")


def mark_returned():
    print("\n===== MARK AS RETURNED =====")
    view_items()

    if len(items) == 0:
        return

    item = find_by_id(ask_id())

    if item is None:
        print("Item ID not found.")

    elif item["status"] != "Found":
        print("Only Found items can be returned.")

    else:
        item["status"] = "Returned"
        save_items()
        print("Item marked as returned!")


# SUMMARY AND DATA ANALYSIS

def view_summary():
    print("\n===== ITEM SUMMARY =====")

    lost = 0
    found = 0
    returned = 0

    categories = {}
    dates = {}

    for item in items:

        if item["status"] == "Lost":
            lost += 1

        elif item["status"] == "Found":
            found += 1

        elif item["status"] == "Returned":
            returned += 1

        category = item["category"]
        categories[category] = categories.get(category, 0) + 1

        day = item["date_added"]
        dates[day] = dates.get(day, 0) + 1

    total = len(items)

    print("Total Items:", total)
    print("Lost Items:", lost)
    print("Found Items:", found)
    print("Returned Items:", returned)

    if total == 0:
        print("No data available for analysis.")
        return

    percentage = returned / total * 100

    print("Returned Percentage: {:.1f}%".format(percentage))

    common = max(categories, key=categories.get)

    print("Most Recorded Category:", common)
    print("Number of Items:", categories[common])

    print("\nItems Recorded by Date:")

    for day in sorted(dates):
        print(day + ":", dates[day], "item(s)")


# MAIN MENU

def main():
    load_items()

    while True:

        print("\n======================================")
        print("       FINDIT: CAMPUS LOST-AND-FOUND")
        print("======================================")

        print("1. Add Lost Item")
        print("2. Add Found Item")
        print("3. View All Items")
        print("4. Search Item")
        print("5. Find Match")
        print("6. Mark as Returned")
        print("7. Update Item")
        print("8. Delete Item")
        print("9. View Summary")
        print("10. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_item("Lost")

        elif choice == "2":
            add_item("Found")

        elif choice == "3":
            view_items()

        elif choice == "4":
            search_item()

        elif choice == "5":
            find_match()

        elif choice == "6":
            mark_returned()

        elif choice == "7":
            update_item()

        elif choice == "8":
            delete_item()

        elif choice == "9":
            view_summary()

        elif choice == "10":
            print("Thank you for using FINDIT!")
            break

        else:
            print("Invalid choice! Enter a number from 1 to 10.")


if __name__ == "__main__":
    main()