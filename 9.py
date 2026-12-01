#27 November 2027
#ADVANCED MATRIX MULTIPLICATION
a = int(input("Enter rows of MatrixA: "))
b = int(input("Enter columns of MatrixA:"))
c = int(input("\nEnter rows of MatrixB: "))
d = int(input("Enter columns of MatrixB:"))
print()

if b != c:
    print("\nMatrix Multiplication is not possible. (No. of column of MatrixA = No. of row of MatrixB )")
else:
    mat1 = []

    for i in range (a):
        row1 = []
        for j in range (b):
            val1 = list(map(int,input(f"Value of Matrix A at the position {i+1} Row ans {j+1} column :").split()))
            row1.append(val1)
        mat1.append(row1)
    print()
    mat2 = []

    for i in range (c):
        row2 = []
        for j in range (d):
            val2 = list(map(int,input(f"Value of Matrix B at the position {i+1} Row ans {j+1} column :").split()))
            row2.append(val2)
        mat2.append(row2)
print("\nMatrix A")
for i in range (a):
    for j in range (b):
        print(*mat1[i][j],end = " ")
    print()

print("\nMatrix B")
for i in range (c):
    for j in range (d):
        print(*mat2[i][j],end = " ")
    print()
result = []
for i in range (a):
    row = []
    for j in range (d):
        row.append(0)
    result.append(row)

for i in range (a):
    for j in range (d):
        for k in range (b):
            result[i][j] += mat1[i][k][0] * mat2[k][j][0]
print("\nResultant Matrix")
total_sum = 0
for i in range (a):
    for j in range (d):
        print(result[i][j], end = " ")
        total_sum += result[i][j]
    print()

print(f"\nSum of all elements in the resultant matrix : {total_sum}")












       



