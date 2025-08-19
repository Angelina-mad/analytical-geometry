import random as r

def print_matrix(matrix):
    """Красиво выводит матрицу"""
    for row in matrix:
        print(" ".join(f"{elem:3}" for elem in row))

def generate_diagonal():
    """Генерирует диагональную матрицу"""
    matrix = [[0]*5 for _ in range(5)]
    for i in range(5):
        matrix[i][i] = r.randint(-9, 9)
    return matrix

def generate_scalar():
    """Генерирует скалярную матрицу"""
    c = r.randint(-9, 9)
    matrix = [[0]*5 for _ in range(5)]
    for i in range(5):
        matrix[i][i] = c
    return matrix

def generate_identity():
    """Генерирует единичную матрицу"""
    matrix = [[0]*5 for _ in range(5)]
    for i in range(5):
        matrix[i][i] = 1
    return matrix

def generate_upper_triangular():
    """Генерирует верхнюю треугольную матрицу"""
    matrix = [[0]*5 for _ in range(5)]
    for i in range(5):
        for j in range(5):
            if i <= j:
                matrix[i][j] = r.randint(-9, 9)
    return matrix

def generate_lower_triangular():
    """Генерирует нижнюю треугольную матрицу"""
    matrix = [[0]*5 for _ in range(5)]
    for i in range(5):
        for j in range(5):
            if i >= j:
                matrix[i][j] = r.randint(-9, 9)
    return matrix

def generate_step():
    """Генерирует ступенчатую матрицу"""
    matrix = [[0]*5 for _ in range(5)]
    for i in range(3):
        for j in range(5):
            if i <= j:
                matrix[i][j] = r.randint(-9, 9)
    return matrix

def main():
    print("Выберите действие:")
    print("1. Сгенерировать матрицу")
    print("2. Matrix arithmetic")

    choice = int(input("Ваш выбор: "))

    if choice == 1:
        print("\nВыберите тип матрицы:")
        print("1. Диагональная")
        print("2. Диагональная (скалярная)")
        print("3. Диагональная (единичная)")
        print("4. Верхняя треугольная")
        print("5. Нижняя треугольная")
        print("6. Ступенчатая")

        matrix_type = int(input("Ваш выбор: "))

        if matrix_type == 1:
            matrix = generate_diagonal()
        elif matrix_type == 2:
            matrix = generate_scalar()
        elif matrix_type == 3:
            matrix = generate_identity()
        elif matrix_type == 4:
            matrix = generate_upper_triangular()
        elif matrix_type == 5:
            matrix = generate_lower_triangular()
        elif matrix_type == 6:
            matrix = generate_step()
        else:
            print("Неверный выбор!")
            return

        print("\nСгенерированная матрица:")
        print_matrix(matrix)

    elif choice == 2:
        print("Matrix arithmetic - функционал в разработке")

if __name__ == "__main__":
    main()
