# Name: Chunendra Chouhan | Roll No: RU-25-10434 | Unit: 1 | Question: 1.3
def grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    return "F"

students = []
n = int(input("Enter number of students: "))
if n <= 0:
    raise ValueError("Number of students must be positive.")

for _ in range(n):
    roll = input("Enter roll number: ")
    name = input("Enter student name: ")
    marks = tuple(float(input(f"Enter marks for subject {i+1} (out of 100): ")) for i in range(4))
    if any(mark < 0 or mark > 100 for mark in marks):
        raise ValueError("Marks must be between 0 and 100.")
    students.append((roll, name, marks))

results = []
subject_totals = [0.0] * 4
passed_all = 0

for roll, name, marks in students:
    total = sum(marks)
    percentage = total / 4
    results.append((roll, name, marks, total, percentage, grade(percentage)))
    for i, mark in enumerate(marks):
        subject_totals[i] += mark
    if all(mark >= 40 for mark in marks):
        passed_all += 1

ranked = sorted(results, key=lambda item: item[4], reverse=True)
print("ROLL  NAME                 TOTAL  PERCENT  GRADE")
for roll, name, marks, total, percentage, letter in ranked:
    print(f"{roll:<5} {name:<20} {total:>5.1f}  {percentage:>6.2f}%  {letter}")

print("Class topper:", ranked[0][1], "-", f"{ranked[0][4]:.2f}%")
print("Lowest scorer:", ranked[-1][1], "-", f"{ranked[-1][4]:.2f}%")
print("Subject averages:", tuple(round(total / n, 2) for total in subject_totals))
print("Students passing all subjects:", passed_all)
print("Ranked tuple:", tuple(item[1] for item in ranked))
