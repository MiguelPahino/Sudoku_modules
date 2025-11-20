Proyecto Sudoku Modules
====================================================

Kata sobre programación modular en Python, a partir de uno de los ejercicios propuestos en el _problem set_ de la _Lesson 3: How to Manage Data_ del curso [_Intro to computer science_](https://www.youtube.com/watch?v=9nkR2LLPiYo&list=PLAwxTw4SYaPmjFQ2w9j05WDX8Jtg5RXWW) del Profesor Dave Evans [@evansuva](https://github.com/evansuva) en Udacity. 

Uso
===

Para el uso de `sudoku.py` hay que hacer los siguientes pasos:

`$ python3 sudoku.py`

Ejecutar `checkSudoku.py` desde el directorio raíz del proyecto IS NOT OK porque cambia el path a .. las rutas relativas a las depedencias no se construyen bien.

Ejecutar `checkSudoku.py` desde el directorio src del proyecto IS OK.

Casos test
==========

En los casos test usé pytest. Para todos los test usé `markers` parametrizados con python, el uso de los markers es:

`pytest -m nombre_del_marker`

Todos los `markers` y sus utilidades están en `pytest.ini`.

