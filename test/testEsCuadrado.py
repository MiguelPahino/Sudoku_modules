import casosTest.casosTestSudoku as casosTest
from src.checkCuadrado import checkCuadrado
import pytest

@pytest.mark.esCuadrado
@pytest.mark.parametrize(
    "sudoku, esperado",
    [
        (casosTest.correcto,True),
        (casosTest.reapetedNumberRow,True),
        (casosTest.noCuadradoA,False),
        (casosTest.noCuadradoB,False),
        (casosTest.listaVacia,False),
    ],
)
def testEsCuadrado(sudoku,esperado):
    assert checkCuadrado(sudoku) is esperado