# DIBS

A matching algorithm to help people find their perfect match. Group 15's project for Algorithmic Thinking and Programming (ATP).

Given two groups of fictional adults, DIBS checks who may be matched, scores how compatible each allowed pair is, and recommends every Group A person their top two Group B matches.

## How to run

    python3 main.py

Then pick an option from the menu. Option 4 runs our demo cases (2 normal cases and 1 edge case). Each module also has its own test file, for example `python3 test_eligibility.py`.

## Modules

| File | What it does | Written by |
|---|---|---|
| `profiles_aditi.py` | Sample profiles and validation | Aditi |
| `eligibility_abhinay.py` | The four eligibility rules | Abhinay |
| `interests_anvika.py` | Shared interests score | Anvika |
| `scoring_nitya.py` | Weighted compatibility score | Nitya |
| `recommendations_aman.py` | Selection sort and top two | Aman |
| `main.py` | Menu and demo cases | Everyone |

## Demo website

For the presentation we also use a demo website that walks through the same steps as `main.py` (Check, Score, Sort, Show) and gives the same results.

## AI disclosure

The demo website was built by Claude, Anthropic's AI, from our team's prompt. The algorithm and Python code, the sample data, the visual style (taken from our slide deck) and the order of the demo steps all come from Group 15.
