import casosTest.casosTestSudoku as casosTest
from src.checkFilas import checkFilas
import pytest

@pytest.mark.checkFilas
@pytest.mark.parametrize(
    "sudoku, esperado",
    [
        (casosTest.correcto,True),
        (casosTest.reapetedNumberColumn,True),
        (casosTest.higherNumber, True),
        (casosTest.reapetedNumberRow,False),
    ],
)
def testCheckFilas(sudoku,esperado):
    assert checkFilas(sudoku) is esperado