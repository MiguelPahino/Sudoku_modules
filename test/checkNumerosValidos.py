import casosTest.casosTestSudoku as casosTest
from src.checkNumerosValidos import checkColumnas
import pytest

@pytest.mark.checkNumerosValidos
@pytest.mark.parametrize(
    "sudoku, esperado",
    [
        (casosTest.correcto,True),
        (casosTest.reapetedNumberColumn,True),
        (casosTest.higherNumber,False),
        (casosTest.caracteres,False),
    ],
)
def testNumerosValidos(sudoku,esperado):
    assert checkColumnas(sudoku) is esperado