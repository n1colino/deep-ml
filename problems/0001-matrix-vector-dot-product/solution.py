def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    if len(a[0]) != len(b):
        return -1
    else:
        vector = []
        for i in range(len(a)):
            filas = []
            for j in range(len(a[i])):
                filas.append(a[i][j] * b[j])
            vector.append(sum(filas))
        return vector