# Vampire Numbers

A GUI application that checks whether a number is a vampire number: a number with an even number of digits that can be written as the product of two 'fangs' using exactly its own digits.

## How it works

Enter a number with an even number of digits (at least 4). The app searches for two factors that multiply to it while together using all of its digits, and shows the factorization if found.

## Screenshot

<!-- Add a screenshot of the running app here. Take a screenshot when the app
     is open, save it as screenshot.png in this folder, and it will show up below. -->

![screenshot](screenshot.png)

## Concepts

Factor search, digit matching, input validation, PyQt5 GUI

## Run it

```bash
python vampireEx.py
```

Keep `vampireEx.py` and `vampire.ui` in the same folder.
