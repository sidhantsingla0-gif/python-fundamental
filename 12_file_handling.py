from pathlib import Path

output_file = Path(__file__).resolve().parent / "output.txt"

lines = [
    "this is a test",
    "this is my life",
    "this is my world",
]

# Write lines to file
with output_file.open("w", encoding="utf-8") as file:
    for line in lines:
        file.write(line + "\n")

# Append a new line
new_entry = "this is my python journey"
with output_file.open("a", encoding="utf-8") as file:
    file.write(new_entry + "\n")

# Read file contents safely
try:
    with output_file.open("r", encoding="utf-8") as file:
        saved_lines = file.readlines()

    print("".join(saved_lines))
    print("Total lines:", len(saved_lines))
except FileNotFoundError:
    print("output.txt was not found.")

# Handling a missing file gracefully
try:
    with open("missing_file.txt", "r", encoding="utf-8") as file:
        print(file.read())
except FileNotFoundError:
    print("missing_file.txt was not found.")
