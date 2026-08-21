def calculate_grade(average):
    if average >= 80:
        return "A+"
    elif average >= 70:
        return "A"
    elif average >= 60:
        return "B"
    elif average >= 50:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "F"


print("===== Student Grade Calculator =====")

name = input("Enter student name: ")

math = float(input("Enter Math marks: "))
programming = float(input("Enter Programming marks: "))
database = float(input("Enter Database marks: "))

total = math + programming + database
average = total / 3

grade = calculate_grade(average)

print("\n===== Result =====")
print(f"Student: {name}")
print(f"Total Marks: {total:.2f}")
print(f"Average: {average:.2f}")
print(f"Grade: {grade}")
