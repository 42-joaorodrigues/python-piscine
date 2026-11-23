# Python - 2 - DataTable

## Grade

-

## Exercises

| Ex | Title | Status |
|----|-------|--------|
| 00 | Load my Dataset | Done |
| 01 | Draw my country | Done |
| 02 | Compare my country | Done |
| 03 | Draw my year | Done |

Datasets used by the exercises are in [`assets/`](assets).

## Highlights

**ex00: loader.** Every exercise reuses one `load()` that prints the
dimensions and returns `None` on a bad path or format.

**ex01: Luxembourg life expectancy, 1800–2100:**

![life](screenshots/life.png)

**ex02: Luxembourg vs Iceland.** Population strings like `3.25M`/`127k`
are converted to numbers and the y axis is formatted back as k/M:

![population](screenshots/population.png)

**ex03: life expectancy vs GDP in 1900**, log x axis. A positive but
loose correlation: richer countries tended to live longer.

![projection](screenshots/projection.png)

## Run an exercise

```bash
cd ex01
python3 aff_life.py
```
