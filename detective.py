from pathlib import Path

path_input = input("Enter path: ")

path = Path(path_input)

print(path.exists())
print(path.is_dir())
