import eligibility_abhinay as eligibility
import profiles_aditi as profiles

def check(test_name, expected, actual):
  """Print PASS or FAIL for one test, and return True if it passed"""
  if expected == actual:
    print("PASS " + test_name)
    return True
  print("FAIL " + test_name)
  print("        expected: " + str(expected))
  print("        actual:   " + str(actual))
  return False

def make_person():
  """Return a new test candidate: 24, category C2, open to C1 aged 22 to 28."""
  return {
        "id": "P1",
        "name": "Person",
        "age": 25,
        "category": "C1",
        "preferred_categories": ["C2"],
        "min_age": 20,
        "max_age": 30,
        "active": True,
    }


def make_other():
    """Return a new test candidate: 24, category C2, open to C1 aged 22 to 28."""
    return {
        "id": "P2",
        "name": "Other",
        "age": 24,
        "category": "C2",
        "preferred_categories": ["C1"],
        "min_age": 22,
        "max_age": 28,
        "active": True,
    }


def ids_of(profile_list):
    """Return a list of just the IDs, so results are easy to compare."""
    return [profile["id"] for profile in profile_list]

print("Testing eligibility.py")
print("----------------------")
results = []

person = make_person()
other = make_other()
results.append(check("Both active", True, eligibility.both_active(person, other)))
results.append(check("Ages match both ways", True, eligibility.ages_match(person, other)))
results.append(check("Categories match both ways", True, eligibility.categories_match(person, other)))
results.append(
    check("Eligible pair gives an empty reason", "", eligibility.eligibility_reason(person, other))
)


person = make_person()
results.append(
    check(
        "A profile cannot be matched with itself",
        "same profile",
        eligibility.eligibility_reason(person, person),
    )
)


person = make_person()
other = make_other()
other["active"] = False
results.append(
    check(
        "Inactive candidate is not eligible",
        "not active",
        eligibility.eligibility_reason(person, other),
    )
)


person = make_person()
other = make_other()
person["active"] = False
results.append(
    check(
        "Inactive person is not eligible",
        "not active",
        eligibility.eligibility_reason(person, other),
    )
)


person = make_person()
other = make_other()
other["age"] = 31  # too old for the person (20 to 30)
results.append(
    check(
        "Candidate outside the person's age range fails",
        False,
        eligibility.ages_match(person, other),
    )
)


person = make_person()
other = make_other()
person["age"] = 29  # the person likes the candidate, but 29 is outside the candidate's 22 to 28
results.append(
    check(
        "Age check fails if only ONE side is happy",
        "age preferences do not match",
        eligibility.eligibility_reason(person, other),
    )
)


person = make_person()
other = make_other()
other["age"] = 20  # exactly the person's minimum
person["age"] = 28  # exactly the candidate's maximum
results.append(
    check(
        "Ages exactly on the limits are accepted",
        True,
        eligibility.ages_match(person, other),
    )
)


person = make_person()
other = make_other()
other["preferred_categories"] = ["C3"]  # the candidate is not open to C1
results.append(
    check(
        "Category check fails if only ONE side accepts",
        "category preferences do not match",
        eligibility.eligibility_reason(person, other),
    )
)


person = make_person()
other = make_other()
person["preferred_categories"] = ["C2", "C3", "C4"]
results.append(
    check(
        "A person can be open to several categories",
        True,
        eligibility.categories_match(person, other),
    )
)


person = make_person()
results.append(
    check(
        "An empty candidate list gives no eligible candidates",
        [],
        eligibility.find_eligible_candidates(person, []),
    )
)


good = make_other()
asleep = make_other()
asleep["id"] = "P3"
asleep["active"] = False
too_young = make_other()
too_young["id"] = "P4"
too_young["age"] = 19
found = eligibility.find_eligible_candidates(person, [good, asleep, too_young])
results.append(check("Only the eligible candidate is kept", ["P2"], ids_of(found)))

print()
print("(Validation prints a line for every profile it skips.)")
group_a = profiles.keep_valid_profiles(profiles.GROUP_A)
group_b = profiles.keep_valid_profiles(profiles.GROUP_B)
diya = group_a[1]
rohan = group_a[4]
results.append(
    check(
        "Diya (A2) has four eligible candidates",
        ["B1", "B3", "B4", "B5"],
        ids_of(eligibility.find_eligible_candidates(diya, group_b)),
    )
)
results.append(
    check(
        "EDGE CASE: Rohan (A5) has no eligible candidates",
        [],
        ids_of(eligibility.find_eligible_candidates(rohan, group_b)),
    )
)
