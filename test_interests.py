# test_interests.py
# MEMBER 3 tests interests_anvika.py
# Run with:  python3 test_interests.py   (Mac)   or   python test_interests.py   (Windows)

import interests_anvika as interests


def check(test_name, expected, actual):
    """Print PASS or FAIL for one test, and return True if it passed."""
    if expected == actual:
        print("PASS  " + test_name)
        return True
    print("FAIL  " + test_name)
    print("        expected: " + str(expected))
    print("        actual:   " + str(actual))
    return False


def person_with(interest_list):
    """Return a tiny test profile that only has interests."""
    return {"interests": interest_list}


print("Testing interests.py")
print("--------------------")
results = []

# --- Cleaning ---
results.append(check("Spaces, capitals and repeats are tidied up", {"hiking", "chess"},
                     interests.clean_interests([" Hiking", "hiking", "CHESS", ""])))
results.append(check("An empty list gives an empty set", set(), interests.clean_interests([])))

# --- The worked example from the report ---
aarav = person_with(["hiking", "chess", "jazz"])
ananya = person_with(["hiking", "chess", "cooking", "movies"])
results.append(check("Shared interests", {"hiking", "chess"}, interests.shared_interests(aarav, ananya)))
results.append(check("Combined interests", {"hiking", "chess", "jazz", "cooking", "movies"},
                     interests.combined_interests(aarav, ananya)))
results.append(check("Worked example: 2 shared / 5 combined = 0.4", 0.4, interests.interest_score(aarav, ananya)))
results.append(check("The order of the two people does not matter", interests.interest_score(aarav, ananya),
                     interests.interest_score(ananya, aarav)))
results.append(check("Describe shared interests", "chess, hiking (2 of 5)",
                     interests.describe_interests(aarav, ananya).strip()))

# --- No shared interests ---
dancer = person_with(["dancing", "art"])
gamer = person_with(["gaming", "football"])
results.append(check("No shared interests gives 0", 0.0, interests.interest_score(dancer, gamer)))
results.append(check("Describe no shared interests", "no shared interests",
                     interests.describe_interests(dancer, gamer)))

# --- Empty interest lists ---
empty_1 = person_with([])
empty_2 = person_with([])
results.append(check("Both empty gives 0 (no dividing by zero)", 0.0, interests.interest_score(empty_1, empty_2)))
results.append(check("One empty gives 0", 0.0, interests.interest_score(empty_1, gamer)))

# --- Other values ---
same_1 = person_with(["music", "travel"])
same_2 = person_with(["Travel ", "MUSIC"])
results.append(check("Same interests written differently give 1", 1.0, interests.interest_score(same_1, same_2)))

one_of_three = interests.interest_score(person_with(["a", "b"]), person_with(["b", "c"]))
results.append(check("1 shared out of 3 gives 0.33 (rounded)", 0.33, round(one_of_three, 2)))

blanks = person_with(["", "   "])
results.append(check("A list of only blanks counts as no interests", 0.0, interests.interest_score(blanks, blanks)))

kabir = person_with(["football", "gaming", "movies"])
priya = person_with(["football", "movies", "music", "gaming"])
results.append(check("Kabir and Priya: 3 shared / 4 combined = 0.75", 0.75, interests.interest_score(kabir, priya)))

# --- Summary ---
passed = 0
for result in results:
    if result:
        passed = passed + 1
print()
print(str(passed) + " of " + str(len(results)) + " tests passed.")
