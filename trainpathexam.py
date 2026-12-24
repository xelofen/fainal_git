# from pathlib import Path
# pathfile = Path("path_file.txt")
# cities = pathfile.read_text()
# cities = cities.rstrip()
# cities = cities.splitlines()
# city_text= ""
# for city in cities:
#     print("Cities:",city)
# print("Number of cities:",len(cities))
# if "Tehran" in cities:
#     print("Tehran is a city")
# else:
#     print("city name is not True")
# for mix_c in cities:
#     city_text += mix_c.rstrip()
#     print(city_text)

# from pathlib import Path
# pathfile1 = Path("mogo.txt")
# Brands = pathfile1.read_text()
# Brands = Brands.rstrip()
# Brands = "Samsung\n"
# Brands += "Apple\n"
# Brands += "Asus\n"
# pathfile1.write_text(Brands)
# for brand in Brands:
#     print("Brands",brand)

print("Give mme 2 number , and i'll divide them")
print("press 'q' to quit")
try:
    while True:
        first_number = input("\nFirst number :")
        if first_number == "q":
            break
        second_number = input("Second number :")
        if second_number == "q":
            break
        answer = int(first_number) / int(second_number)
        print ("The result is :",answer)
except ZeroDivisionError:
    print("You cant divide number to 0")

from pathlib import Path

path = Path("sara.txt")
try:
    content = path.read_text(encoding="utf-8")
except FileNotFoundError:
    print(f"ther is not any file with {path} name")


from pathlib import Path
path1 = Path("random.txt")
try:
    content1 = path1.read_text(encoding="utf-8")
except FileNotFoundError:
    print(f"ther is not any file with {path1} name")
else:
    word = content1.rstrip()
    num_contents = len(content1)
    print(f"the {path1} file has about {num_contents} words.")


from pathlib import Path

def count_word(path):
    try:
        wo_read = path.read_text(encoding="utf-8")

    except FileNotFoundError:
        print(f"There is no file with {path.name} name")

    else:
        wordd = wo_read.split()
        count_num = len(wordd)

        print(f"The {path.name} file has about {count_num} words.")


file_names = ["path_file.txt", "random.txt", "new_path.txt"]

for file_name in file_names:
    path = Path(file_name)
    count_word(path)

from pathlib import Path
import json
mobile_brands = ["sasumg","Apple","Sony","Huawei","Nokia"]
path1 = Path("new_file.json")
add_json = json.dumps(mobile_brands)
path1.write_text(add_json)

from pathlib import Path
import json
path = Path("new_file.json")
coksd = path.read_text()
mob_info = json.loads(coksd)
print(mob_info)
print("My name is hossein and i have 10 years old")