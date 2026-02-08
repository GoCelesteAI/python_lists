# Grocery List Manager

items = []

print("Grocery List Manager")
print("Commands: add, remove, show, quit")

# Main loop
while True:
  cmd = input("\nCommand: ")

  # Add an item
  if cmd == "add":
    item = input("Item to add: ")
    if item in items:
      print(f"{item} is already in the list!")
    else:
      items.append(item)
      print(f"Added {item}")

  # Remove an item
  elif cmd == "remove":
    item = input("Item to remove: ")
    if item in items:
      items.remove(item)
      print(f"Removed {item}")
    else:
      print(f"{item} not found!")

  # Show sorted list
  elif cmd == "show":
    if len(items) == 0:
      print("List is empty!")
    else:
      items.sort()
      print(f"\nGrocery List ({len(items)} items):")
      for i, item in enumerate(items, 1):
        print(f"  {i}. {item}")

  # Quit
  elif cmd == "quit":
    print(f"Final list: {items}")
    break

  else:
    print("Unknown command!")
