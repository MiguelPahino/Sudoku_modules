
def checkSudoku(sudoku):

    from src.checkCuadrado import checkCuadrado
    from src.checkNumerosValidos import checkColumnas 
    from src.checkFilas import checkFilas
    from src.checkColumnas import checkColumnas

    return checkCuadrado(sudoku) and checkColumnas(sudoku) and checkFilas(sudoku) and checkColumnas(sudoku)

