
def checkCuadrado(sudoku):
    """Checks if it is squared"""


    if not isinstance(sudoku, list):
        return False
    
    if not sudoku or not all(sudoku):
        return False

    for row in sudoku:
        if len(row) != len(sudoku):
            return False
    return True

