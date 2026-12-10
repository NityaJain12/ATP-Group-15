import recommendations_aman as recommendations


def check(test_name, expected, actual):
    """Print PASS or FAIL for one test, and return True if it passed."""
    if expected == actual:
        print("PASS  " + test_name)
        return True
    print("FAIL  " + test_name)
    print("        expected: " + str(expected))
    print("        actual:   " + str(actual))
    return False


def make_rec(rec_id, name, score):
    """Return one recommendation dictionary."""
    return {"id": rec_id, "name": name, "score": score}

def ids_of(rec_list):
    """Return a list of just the IDs, so results are easy to compare."""
    ids = []
    for rec in rec_list:
        ids.append(rec["id"])
    return ids


print("Testing recommendations.py")
print("--------------------------")
results = []
# --- comes_first ---
high = make_rec("B1", "Ishaan", 84.0)
low = make_rec("B3", "Vikram", 76.0)
results.append(check("Higher score comes first", True, recommendations.comes_first(high, low)))
results.append(check("Lower score does not come first", False, recommendations.comes_first(low, high)))

tie_1 = make_rec("B1", "Ishaan", 70.0)
tie_2 = make_rec("B2", "Ananya", 70.0)
results.append(check("Equal scores: smaller ID comes first", True, recommendations.comes_first(tie_1, tie_2)))
results.append(check("Equal scores: bigger ID does not come first", False,
                     recommendations.comes_first(tie_2, tie_1)))

# --- NORMAL CASE 2: Diya's four candidates in a mixed-up order ---
diya_list = [
    make_rec("B5", "Arjun", 61.0),
    make_rec("B1", "Ishaan", 84.0),
    make_rec("B4", "Nikhil", 46.0),
    make_rec("B3", "Vikram", 76.0),
]
sorted_list = recommendations.sort_by_score(diya_list)
results.append(check("Sorted from highest to lowest score", ["B1", "B3", "B5", "B4"], ids_of(sorted_list)))
results.append(check("The original list is not changed", ["B5", "B1", "B4", "B3"], ids_of(diya_list)))
results.append(check("Top two are the two highest, in order", ["B1", "B3"],
                     ids_of(recommendations.top_two(sorted_list))))

# --- Equal scores ---
tied_list = [
    make_rec("B2", "Ananya", 70.0),
    make_rec("B1", "Ishaan", 70.0),
    make_rec("B3", "Vikram", 90.0),
]
results.append(check("Equal scores are put in ID order", ["B3", "B1", "B2"],
                     ids_of(recommendations.sort_by_score(tied_list))))

all_tied = [
    make_rec("B9", "Dev", 65.0),
    make_rec("B4", "Nikhil", 65.0),
    make_rec("B6", "Priya", 65.0),
]
results.append(check("Three equal scores: top two are the two smallest IDs", ["B4", "B6"],
                     ids_of(recommendations.top_two(recommendations.sort_by_score(all_tied)))))

# --- Short and empty lists ---
results.append(check("Sorting an empty list gives an empty list", [], recommendations.sort_by_score([])))
one = [make_rec("B6", "Priya", 90.0)]
results.append(check("Sorting a list of one gives the same list", ["B6"],
                     ids_of(recommendations.sort_by_score(one))))
results.append(check("Top two of a list of one gives one", 1, len(recommendations.top_two(one))))
two = [make_rec("B1", "Ishaan", 84.0), make_rec("B3", "Vikram", 76.0)]
results.append(check("Top two of a list of two gives both", ["B1", "B3"], ids_of(recommendations.top_two(two))))
results.append(check("EDGE CASE: top two of an empty list gives nothing", [], recommendations.top_two([])))

# --- Formatting ---
rec = make_rec("B2", "Ananya", 61.0)
results.append(check("One line of output", "1. Ananya (B2) - score 61.0",
                     recommendations.format_recommendation(1, rec)))

# --- Summary ---
passed = 0
for result in results:
    if result:
        passed = passed + 1
print()
print(str(passed) + " of " + str(len(results)) + " tests passed.")

# --- Printed output, to check by eye ---
print()
print("What the user sees (check by eye):")
person = {"id": "A2", "name": "Diya"}
recommendations.show_recommendations(person, recommendations.top_two(sorted_list))
nobody = {"id": "A5", "name": "Rohan"}
recommendations.show_recommendations(nobody, [])
