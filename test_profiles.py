# test_profiles.py
# MEMBER 1 tests profiles.py


import profiles


def check(test_name, expected, actual):
    """ Print PASS or FAIL for one test, and return True if it passed."""
    if expected == actual:
        print("PASS  " + test_name)
        return True
    print("FAIL  " + test_name)
    print("        expected: " + str(expected))
    print("        actual:   " + str(actual))
    return False


def sample_profile():
    """Return a brand-new valid profile that each test can change."""
    return {
        "id": "T1",
        "name": "Test Person",
        "age": 25,
        "category": "C1",
        "preferred_categories": ["C2"],
        "min_age": 21,
        "max_age": 30,
        "interests": ["music", "travel"],
        "goal": "long-term",
        "communication": "text",
        "lifestyle": "flexible",
        "active": True,
    }


print("Testing profiles.py")
print("-------------------")
results = []

# --- The real data ---
print()
print("(Validation prints a line for every profile it skips.)")
valid_a = profiles.keep_valid_profiles(profiles.GROUP_A)
valid_b = profiles.keep_valid_profiles(profiles.GROUP_B)
results.append(check("All 6 Group A profiles are valid", 6, len(valid_a)))
results.append(check("8 of the 9 Group B profiles are valid (B8 is incomplete)", 8, len(valid_b)))

all_adults = True
for profile in profiles.GROUP_A + profiles.GROUP_B:
    if profile["age"] < 18:
        all_adults = False
results.append(check("Every profile in the data is 18 or older", True, all_adults))
print()

# --- Complete and incomplete profiles ---
profile = sample_profile()
results.append(check("A complete profile has no missing fields", [], profiles.find_missing_fields(profile)))
results.append(check("A complete profile has no problems", [], profiles.profile_problems(profile)))

profile = sample_profile()
del profile["lifestyle"]
results.append(check("Missing one field is found", ["lifestyle"], profiles.find_missing_fields(profile)))
