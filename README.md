# PyQt5 Mini-Applications

A collection of small desktop applications I built in high school using **Python**
and **PyQt5**, with the interfaces designed in **Qt Designer**. Each project is a
complete little GUI app: it takes user input through a window, runs some logic, and
shows the result.

I built these to explore two things at once: interesting algorithmic problems
(prime numbers, Smith numbers, vampire numbers, ciphers, permutations...) and how
to wrap them in a real graphical interface instead of just a console.

Each project lives in its own folder with three files:
- a `.py` file — the logic and the event handling
- a `.ui` file — the interface, built visually in Qt Designer
- a `README.md` — a short description and a screenshot

The code is kept as I originally wrote it. The only changes I made when putting
these online were to use relative file paths (so the apps run on any machine) and
to fix an indentation bug.

## Projects

| Project | What it does |
|---|---|
| [Prime Combinations](prime-combinations) | Finds every prime number hidden as a substring of the digits in a string |
| [Balanced Primes](balanced-primes) | Finds "balanced primes" (p² greater than previous prime × next prime) inside a number |
| [Smith Numbers](smith-numbers) | Detects Smith numbers among randomly generated values |
| [Vampire Numbers](vampire-numbers) | Checks whether a number is a vampire number and shows its fangs |
| [Caesar Cipher](caesar-cipher) | Encrypts a sentence with a shifting Caesar-style cipher |
| [Derangement Checker](derangement) | Generates and completes derangements (permutations with no fixed point) |
| [Consecutive Digits](consecutive-digits) | Checks if two numbers' digits form a run of consecutive distinct digits |
| [Word Guessing Game](word-guessing-game) | Guess a random 5-letter word in a limited number of tries |
| [Array Search Game](array-search-game) | Build an array of words, then search for a random one |
| [Decryption Game](decryption-game) | Encode numbers (1–26) and decrypt them back into letters |

## Technologies

- **Python 3**
- **PyQt5** — desktop GUI framework
- **Qt Designer** — visual interface design (`.ui` files)
- **NumPy** — used in some projects for arrays

## Running a project

Each project runs on its own. You need PyQt5 installed:

```bash
pip install PyQt5 numpy
```

Then, from inside a project's folder:

```bash
python <project_file>.py
```

Keep the `.py` and `.ui` files together in the same folder — the program loads the
`.ui` interface at startup.

## A note on these projects

These are high-school projects, built while I was learning. Some of the code could
be written more concisely today, but I've kept it authentic. What I like about this
collection is that every project is a complete, working application with a real
interface — from the algorithm all the way to the button you click.
