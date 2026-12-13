from pathlib import Path

path_input = input("Enter path: ")

path = Path(path_input)

if not path.exists():
    print("\n\t\t\tThe evidence location does not exist.\n")
elif path.exists() and path.is_dir():
    print("\n\t\t\tInvestigation location confirmed.\n")
else:
    print("\n\t\t\tCase closed. This is a file, not a directory.\n")
