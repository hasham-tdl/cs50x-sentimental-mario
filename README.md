# Sentimental Mario — Double Pyramid in Python

**A Python reimplementation of the C Mario pyramid — same double-pyramid output in fewer lines using Python's string multiplication.**

## What It Does

Prints a double pyramid of `#` characters to a user-specified height using Python's concise string handling.

```
      #  #
     ##  ##
    ###  ###
   ####  ####
```

## Notable Difference from C Version

Python's `" " * n` and `"#" * n` replace three nested for loops, collapsing the row-drawing logic to a single `print` call per row.

## How to Run

```bash
python mario.py
```

---
*CS50x — Week 6: Python (Sentimental)*
