import casosTest.casosTestSudoku as casosTest
from src.checkNumerosValidos import checkColumnas
import pytest

@pytest.mark.checkColumnas
@pytest.mark.parametrize(
    "sudoku, esperado",
    [
        (casosTest.correcto,True),
        (casosTest.reapetedNumberColumn,False),
    ],
)
def testCheckColumnas(sudoku,esperado):
    assert checkColumnas(sudoku) is esperado