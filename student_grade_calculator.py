def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


marks = []

for i in range(5):
    while True:
        try:
            mark = float(input(f"Enter marks for subject {i+1}: "))

            if mark < 0 or mark > 100:
                print("Invalid marks! Enter marks between 0 and 100.")
            else:
                marks.append(mark)
                break

        except ValueError:
            print("Invalid input! Please enter numeric marks.")


total = sum(marks)
average = total / len(marks)
grade = calculate_grade(average)

print("\n===== STUDENT RESULT =====")
print("Total Marks:", total)
print("Average Marks:", round(average, 2))
print("Grade:", grade)