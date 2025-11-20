

def checkColumnas(sudoku):
    """Checks if the number is valid"""

    try:
        for row in sudoku:
            for item in row:
                if item > len(sudoku) or item < 1:
                    return False
        return True
    except TypeError:
        return False
    
