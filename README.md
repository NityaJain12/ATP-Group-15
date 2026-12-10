# DIBS

DIBS is a small Python program that compares fictional adult profiles and recommends compatible people.

For each person in **Group A** the program:

1. checks which **Group B** people they are eligible for (4 simple rules),
2. gives every eligible pair a **compatibility score out of 100**,
3. drops scores below **60**,
4. sorts the rest from highest to lowest and shows the **top two**.

It uses only basic Python: variables, `if` / `elif` / `else`, `for` and `while` loops, strings, lists, dictionaries, sets and functions. There is nothing to install.

> This is an algorithm prototype, not a dating app. Every profile is made up and every person is 18 or older.

## How to run it

You need Python 3 (any version from 3.9 up). Open a terminal **inside the project folder**:

| | Mac | Windows |
|---|---|---|
| Run the program | `python3 main.py` | `python main.py` (or `py main.py`) |
| Run one test file | `python3 test_scoring.py` | `python test_scoring.py` |

The menu:

```
1. Show all profiles
2. Show recommendations for everyone in Group A
3. Explain one person's results step by step
4. Run the demo cases (2 normal cases + 1 edge case)
0. Exit
```

Option **4** is the presentation demo. Option **3** asks for an ID such as `A2` and shows, for every candidate, whether they were eligible and what they scored.

## The files

| File | Owner | What it does |
|---|---|---|
| `profiles_aditi.py` | Aditi | The 15 fictional profiles (lists of dictionaries) and the checks that skip incomplete or invalid profiles |
| `eligibility_abhinay.py` | Abhinay | The 4 eligibility rules: different people, both active, ages fit both ways, categories accepted both ways |
| `interests_anvika.py` | Anvika | Interest score with sets: shared interests ÷ all different interests |
| `scoring_nitya.py` | Nitya | Exact-match scores for goal, communication and lifestyle; the weighted score out of 100; the 60-point minimum |
| `recommendations_aman.py` | Aman | Selection sort (highest score first, ties by ID), top two, printing the results |
| `main.py` | All five | Joins the modules together and shows the menu. Each function names its owner |
| `test_*.py` | Team | Tests for each module, using plain `print` statements (84 tests in total) |

## The score in one line

```
Score = 40 x Interest + 30 x Goal + 15 x Communication + 15 x Lifestyle
```

This is the brief's formula, `100 x (0.40 I + 0.30 G + 0.15 C + 0.15 L)`, written with whole-number weights. Interest is a number from 0 to 1. The other three are 1 for an exact match and 0 for no match.

Example: Tejas and Ananya share 2 of their 5 interests (0.4), have the same goal and the same communication style, but different lifestyles: `40 x 0.4 + 30 + 15 + 0 = 61`, which passes the minimum of 60.

The weights are **our team's assumptions**. They are not a scientifically tested measure of compatibility.

## Demo website

For the presentation we also use a demo website that walks through the same steps as `main.py` (Check, Score, Sort, Show) and gives the same results.

## AI disclosure

The demo website was built by Claude, Anthropic's AI, from our team's prompt. The algorithm and Python code, the sample data, the visual style (taken from our slide deck) and the order of the demo steps all come from Group 15.
