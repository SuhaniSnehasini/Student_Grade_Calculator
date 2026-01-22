# Student Grade Calculator

def calculate_grade(marks):
    if marks >= 90:
        return "A", "Excellent work! "
    elif marks >= 80:
        return "B", "Very good! Keep it up! "
    elif marks >= 70:
        return "C", "Good effort! "
    elif marks >= 60:
        return "D", "You passed! Try harder "
    else:
        return "F", "Don’t give up! Learn and improve "


name = input("Enter student name: ")

while True:
    marks = input("Enter marks (0-100): ")

    if marks.isdigit():
        marks = int(marks)
        if 0 <= marks <= 100:
            break
        else:
            print("Marks must be between 0 and 100.")
    else:
        print("Please enter a valid number.")

grade, message = calculate_grade(marks)

print("\nRESULT FOR", name.upper())
print(f"Marks: {marks}/100")
print(f"Grade: {grade}")
print(f"Message: {message}")
