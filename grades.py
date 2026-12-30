students = ["Ali:18\n", "Sara:19\n", "Reza:15\n", "Maryam:20\n"]

try:
    with open("grades.txt", "w", encoding="utf-8") as file:
        file.writelines(students)

    with open("grades.txt", "r", encoding="utf-8") as file:
        lines = file.readlines()

    for line in lines:
        name = line.split(":")[0]
        print(name)

except FileNotFoundError:
    print("Error: file not found")
except OSError:
    print("Error: could not open or read the file")