from core.system_info import SYSTEM_NAME, get_system_status

print("Welcome to", SYSTEM_NAME)
print("1. Check system status")
print("2. Exit")

command = input("Select a command: ")

if command == "1":
    print("System status:", get_system_status())
elif command == "2":
    print("Goodbye, sir.")
else:
    print("Unknown command.")