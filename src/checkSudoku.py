import sys

sys.path.append("..")

from src.checkCuadrado import checkCuadrado
from src.checkNumerosValidos import checkColumnas 
from src.checkFilas import checkFilas
from src.checkColumnas import checkColumnas

def checkSudoku(sudoku):

    return checkCuadrado(sudoku) and checkColumnas(sudoku) and checkFilas(sudoku) and checkColumnas(sudoku)

if __name__ == "__main__":

    import sys

    sys.path.append("..")

    import casosTest.casosTestSudoku as casosTest

    for attr in sorted(casosTest.__dict__):

        if attr.startswith("__"):
            pass
        else:
            print(attr, "=<", checkSudoku(casosTest.__dict__[attr]))