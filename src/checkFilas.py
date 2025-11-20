
def checkFilas(sudoku):
    """Checks all rows searching for equal numbers in them"""    


    for row in sudoku:
        for index, number in enumerate(row):
            if number in row[index+1:]:
                return  False
    return True

