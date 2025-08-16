def input_matrix(rows, columns, name):
    print(f"\nEnter Matrix {name}:")
    matrix = []
    for i in range(rows):
        print(f"Enter Row {i+1} elements:")
        row = list(map(int, input().split()))
        while len(row) != columns:  # to validate column count
            print(f"Please enter exactly {columns} elements!")
            row = list(map(int, input(f"Enter Row {i+1} elements: ").split()))
        matrix.append(row)
    return matrix


def transpose_matrix(A, rows, columns):
    result = []
    for j in range(columns):
        row = []
        for i in range(rows):
            row.append(A[i][j])
        result.append(row)
    return result


def display_matrix(matrix, name):
    print(f"\n{name}:")
    for row in matrix:
        print(row)


print("                    Matrix Transpose Tool                  ")
print("------------------------------------------------------------")
rows = int(input("\nEnter number of rows: "))
cols = int(input("Enter number of columns: "))

A = input_matrix(rows, cols, "A")

transpose = transpose_matrix(A, rows, cols)

display_matrix(A, "Original Matrix A")
display_matrix(transpose, "Transpose of Matrix A")
