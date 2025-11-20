
def checkColumnas(sudoku):
    """Checks all columns searching for equal numbers in them"""
    for indexColumn, column in enumerate(sudoku):
        for inexRow, row in enumerate(sudoku):
            number = row[indexColumn]
            for checkRowIndex, checkRow in enumerate(sudoku):
                if checkRowIndex != inexRow:
                    if number == checkRow[indexColumn]:
                        return False
            
    return True





