import scoring_nitya as scoring


def check(test_name, expected, actual):
    """ Print PASS or FAIL for one test, and return True if it passed."""
    if expected == actual:
        print("PASS  " + test_name)
        return True
    print("FAIL  " + test_name)
    print("        expected: " + str(expected))
    print("        actual:   " + str(actual))
    return False


def make_profile(interest_list, goal, communication, lifestyle):
    """Return a small test profile with only the fields scoring needs."""
    return {"interests": interest_list, "goal": goal,
            "communication": communication, "lifestyle": lifestyle}


print("Testing scoring.py")
print("------------------")
results = []

# Exact matching 
results.append(check("Same value scores 1", 1, scoring.match_score("text", "text")))
results.append(check("Different values score 0", 0, scoring.match_score("text", "call")))
results.append(check("The four weights add up to 100", True, scoring.weights_add_up()))

# NORMAL CASE 1: the worked example (Tejas and Ananya)
tejas = make_profile(["hiking", "chess", "jazz"], "long-term", "text", "early bird")
ananya = make_profile(["hiking", "chess", "cooking", "movies"], "long-term", "text", "night owl")
results.append(check("Worked example: 16 + 30 + 15 + 0 = 61", 61.0, scoring.compatibility_score(tejas, ananya)))
results.append(check("61 passes the minimum", True, scoring.passes_minimum(61.0)))
results.append(check("The score is the same both ways", scoring.compatibility_score(tejas, ananya),
                     scoring.compatibility_score(ananya, tejas)))

breakdown = scoring.score_breakdown(tejas, ananya)
results.append(check("The breakdown shows the total", True, "Total score:   61.0" in breakdown))

#Highest and lowest possible scores
twin_1 = make_profile(["music"], "casual", "mix", "flexible")
twin_2 = make_profile(["music"], "casual", "mix", "flexible")
results.append(check("Everything matches gives 100", 100.0, scoring.compatibility_score(twin_1, twin_2)))

opposite_1 = make_profile(["music"], "casual", "text", "early bird")
opposite_2 = make_profile(["art"], "long-term", "call", "night owl")
results.append(check("Nothing matches gives 0", 0.0, scoring.compatibility_score(opposite_1, opposite_2)))

#Scores near the minimum of 60
no_interests_1 = make_profile([], "casual", "mix", "flexible")
no_interests_2 = make_profile([], "casual", "mix", "flexible")
score = scoring.compatibility_score(no_interests_1, no_interests_2)
results.append(check("No interests but goal, communication and lifestyle match gives 60", 60.0, score))
results.append(check("Exactly 60 passes (60 or more)", True, scoring.passes_minimum(score)))
results.append(check("59.9 is below the minimum", False, scoring.passes_minimum(59.9)))

half_1 = make_profile(["music", "art"], "casual", "mix", "flexible")
half_2 = make_profile(["music", "art"], "long-term", "mix", "flexible")
results.append(check("Without a goal match the best possible is 70", 70.0,
                     scoring.compatibility_score(half_1, half_2)))

low_1 = make_profile(["cooking", "reading", "travel", "photography"], "long-term", "call", "night owl")
low_2 = make_profile(["cooking", "reading", "gaming"], "casual", "call", "night owl")
score = scoring.compatibility_score(low_1, low_2)
results.append(check("Score below the minimum (Diya and Nikhil = 46)", 46.0, score))
results.append(check("46 does not pass", False, scoring.passes_minimum(score)))

#Summary
passed = 0
for result in results:
    if result:
        passed = passed + 1
print()
print(str(passed) + " of " + str(len(results)) + " tests passed.")
print()
print("Breakdown for the worked example, to check by eye:")
print(breakdown)

