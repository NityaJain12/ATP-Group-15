# test_profiles.py
# MEMBER 1 tests profiles.py


import Profiles_Aditi as profiles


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

profile = sample_profile()
del profile["goal"]
del profile["lifestyle"]
results.append(check("Missing two fields are both reported",
                     ["missing goal, lifestyle"], profiles.profile_problems(profile)))

profile = sample_profile()
profile["name"] = "   "
results.append(check("A blank name is a problem", ["name is blank"], profiles.profile_problems(profile)))

# --- Age checks ---
profile = sample_profile()
profile["age"] = 17
results.append(check("Under 18 is rejected", ["user must be 18 or older"], profiles.check_ages(profile)))

profile = sample_profile()
profile["age"] = 18
results.append(check("Exactly 18 is accepted", [], profiles.check_ages(profile)))

profile = sample_profile()
profile["min_age"] = 16
results.append(check("Preferred minimum age under 18 is rejected",
                     ["minimum preferred age must be 18 or more"], profiles.check_ages(profile)))

profile = sample_profile()
profile["min_age"] = 35
profile["max_age"] = 30
results.append(check("Minimum preferred age above maximum is rejected",
                     ["minimum preferred age is bigger than maximum preferred age"],
                     profiles.check_ages(profile)))

profile = sample_profile()
profile["age"] = "25"
results.append(check("Age typed as text is rejected", ["ages must be whole numbers"], profiles.check_ages(profile)))

# --- option checks ---
profile = sample_profile()
profile["goal"] = "marriage"
results.append(check("Unknown relationship goal is rejected",
                     ["unknown relationship goal marriage"], profiles.check_options(profile)))

profile = sample_profile()
profile["category"] = "C9"
results.append(check("Unknown category is rejected", ["unknown category C9"], profiles.check_options(profile)))

profile = sample_profile()
profile["preferred_categories"] = []
results.append(check("No preferred categories is rejected",
                     ["no preferred categories given"], profiles.check_options(profile)))

profile = sample_profile()
profile["active"] = "yes"
results.append(check("Active status must be True or False",
                     ["active status must be True or False"], profiles.check_options(profile)))

profile = sample_profile()
profile["interests"] = "music, travel"
results.append(check("Interests written as one string are rejected",
                     ["interests must be a list"], profiles.check_options(profile)))

profile = sample_profile()
profile["interests"] = []
results.append(check("An empty interests list is allowed", [], profiles.profile_problems(profile)))

# --- keep_valid_profiles ---
print()
results.append(check("An empty profile list gives an empty list", [], profiles.keep_valid_profiles([])))

first = sample_profile()
second = sample_profile() # same ID "T1" as first 
kept = profiles.keep_valid_profiles([first, second])
results.append(check("A duplicate ID is skipped", 1, len(kept)))

good = sample_profile()
bad = sample_profile()
bad["id"] = "T2"
bad["age"] = 17
kept = profiles.keep_valid_profiles([good, bad])
results.append(check("The invalid profile is not kept", 1, len(kept)))
kept_ids = []
for profile in kept:
    kept_ids.append(profile["id"])
results.append(check("Only the valid profile is kept", ["T1"], kept_ids))

# --- Summary ---
passed = 0 
for result in results:
    if result:
        passed = passed + 1 
print()
print(str(passed) + " of " + str(len(results)) + " tests passed.")
                     
                     


                      
                    
                      


