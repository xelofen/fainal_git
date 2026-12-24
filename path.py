from pathlib import Path
path_file = Path("new_path.txt")
Names = path_file.read_text()
Names = Names.rstrip()
Names = Names.splitlines()
names_text = ""
for name in Names:
    names_text += name
    print(names_text)

from pathlib import Path
path_file1 = Path("new_file.txt")
new_path = path_file1.read_text()
new_path = new_path.rstrip()
new_path = new_path.splitlines()
path_file1.write_text("Hello world")

print(new_path)