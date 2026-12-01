# 23rd NOVEMBER 2026 (1)
#STUDENT PERFORMANCE MANAGEMENT SYSTEM
class student:
    def __init__ (self,name,roll_number,marks):
        self.name = name
        self.roll_number = roll_number
        self.marks = marks
        self.total = sum(marks)
        self.average = self.total / len(marks)
        self.grade = self.calculate_grade()

    def calculate_grade(self):
        if self.average >= 90:
                return "A+"
        elif self.average >= 80:
            return "A"
        elif self.average >= 70:
            return "B"
        elif self.average >= 60:
            return "C"
        elif self.average >= 50:
            return "D"
        else:
            return "F"

N = int(input("Enter number of students:"))
students = []

for i in range(1,N+1):
    print(f"Student {i}")
    name = input("Name:")
    roll_number = input("Roll Number: ")
    marks = list(map(int, input("Marks: ").split()))
    print()

    S = student(name, roll_number , marks)
    students.append(S)


print("\n==== STUDENTS REPORT ====")
for S in students:
    print(f"Name:{S.name}")
    print(f"Roll Number:{S.roll_number}")
    print(f"Total:{S.total}")
    print(f"Average:{S.average:.2f}")
    print(f"Grade:{S.grade}")
    print()

topper = students[0]
for S in students:
    if S.average >topper.average:
        topper = S

print("====  CLASS TOPPER ====")
print(f"Name:{topper.name}")
print(f"Roll Number:{topper.roll_number}")
print(f"Average : {topper.average:.2f}")
print()

search_roll = input("Search Roll Number:")
found = False
for S in students:
    if S.roll_number == search_roll:
        print(f"Student Found : {S.name}")
        found = True
        break
if not found:
    print("Student Not Found")


