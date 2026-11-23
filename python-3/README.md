# Python - 3 - OOP

## Grade

-

## Exercises

| Ex | Title | Status |
|----|-------|--------|
| 00 | GOT S1E9 | Done |
| 01 | GOT S1E7 | Done |
| 02 | Now it's weird! | Done |
| 03 | Calculate my vector | Done |
| 04 | Calculate my dot product | Done |

## Highlights

**ex02: diamond inheritance.** `King(Baratheon, Lannister)` relies on the
MRO (`King → Baratheon → Lannister → Character`): `super()` in Baratheon
runs Lannister's `__init__`, then Baratheon's traits win.

```
{'first_name': 'Joffrey', 'is_alive': True, 'family_name': 'Baratheon', 'eyes': 'brown', 'hairs': 'dark'}
```

**ex03: operator overloading.** `calculator` implements `+ - * /` with a
scalar via dunder methods; each operation updates the vector and prints it,
and division by zero is caught.

```
[10.0, 15.0, 20.0] - 5 → [5.0, 10.0, 15.0]
                   / 5 → [1.0, 2.0, 3.0]
```

## Run an exercise

```bash
cd ex00
python3 tester.py
```
