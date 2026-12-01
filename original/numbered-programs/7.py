#27th November 2026
#Matrix Based Student Performance Analyzer

a = int(input("\nEnter number of students:"))
b = int(input("\nEnter number of subjects:"))
print()

mat = []

for i in range (a):
    row = []
    for j in range (b):
        marks = int(input(f"Enter the marks of the student {i+1} in subject {j+1}: "))
        row.append(marks)
    print()
    mat.append(row)

print("======    STUDENT PERFORMANCE REPORT    ======\n")
av = []
ad = []
status = []
for i in mat:
    add = sum(i)
    avg = add/b
    ad.append(add)
    av.append(avg)
    sta = "Pass"
    for x in i:
        if x < 35:
            sta = "Fail"
        break
    status.append(sta)

for i in range (a):
    print(f"Student {i+1}:")
    print(f"Total marks: {ad[i]}")
    print(f"Average: {av[i]:.2f}")
    print(f"Status: {status[i]}\n")

highest = max(ad)
topper = ad.index(highest) + 1
print(f"Highest Scoring Student : Student {topper} ")


subject_avg = []
for j in range (b):
    sub_total = 0
    for i in range (a):
        sub_total += mat[i][j]
    subject_avg.append(sub_total/a)

highest_sa = max(subject_avg)
best_subject = subject_avg.index(highest_sa) + 1
print(f"Highest Scoring Subject : Subject {best_subject} ")

print("Subject Averages:")
for j in range (b):
    print(f"Subject {j+1}: {subject_avg[j]:.2f}")

overall_sum = sum(av)/a
print(f"Overall Class Average: {overall_sum:.2f}\n")

print("Students Above Class Average :")
for i in range (a):
    if av[i] > overall_sum:
        print(f"Student {i+1}")