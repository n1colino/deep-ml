def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    if len(a[0]) != len(b):
        return -1
    else:
        resultado = []
        for i in range(len(a)):
            fila = []
            for j in range(len(b[0])):
                casilla = []
                for k in range(len(b)):
                    casilla.append(a[i][k] * b[k][j])
                fila.append(sum(casilla))
            resultado.append(fila)
        return resultado
