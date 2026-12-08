# main.py
# SHARED BY ALL FIVE MEMBERS
#
# Each function below has one owner who wrote it and explains it.
# The menu and the demo cases were built together.

import profiles
import eligibility
import scoring
import recommendations


def show_profiles(title, profile_list):
    """Aditi. Print every profile in a list, two lines each."""
    print(title)
    for profile in profile_list:
        status = "active"
        if not profile["active"]:
            status = "inactive"

        line_1 = "  " + profile["id"] + " " + profile["name"] + ", age " + str(profile["age"])
        line_1 = line_1 + ", " + profile["category"]
        line_1 = line_1 + " (open to " + ", ".join(profile["preferred_categories"])
        line_1 = line_1 + ", ages " + str(profile["min_age"]) + "-" + str(profile["max_age"]) + ")"

        line_2 = "     interests: " + ", ".join(profile["interests"])
        line_2 = line_2 + " | " + profile["goal"] + ", " + profile["communication"]
        line_2 = line_2 + ", " + profile["lifestyle"] + " | " + status

        print(line_1)
        print(line_2)
    print()


def find_profile(profile_list, user_id):
    """Anvika. Return the profile with this ID, or None if there is none.

    The typed ID is tidied first, so " a2 " still finds "A2".
    """
    wanted = user_id.strip().upper()
    for profile in profile_list:
        if profile["id"] == wanted:
            return profile
    return None


def find_recommendations(person, candidates):
    """Nitya. Return the top recommendations for one person.

    Step 1 (eligibility.py):     keep only the eligible candidates.
    Step 2 (scoring.py):         score each one and keep scores of 60 or more.
    Step 3 (recommendations.py): sort by score and keep the top two.
    """
    eligible = eligibility.find_eligible_candidates(person, candidates)

    passed = []
    for candidate in eligible:
        score = scoring.compatibility_score(person, candidate)
        if scoring.passes_minimum(score):
            passed.append({"id": candidate["id"], "name": candidate["name"], "score": score})

    ranked = recommendations.sort_by_score(passed)
    return recommendations.top_two(ranked)


def explain_person(person, candidates):
    """Abhinay. Show what happened with every candidate, then the result."""
    print("Checking " + person["name"] + " (" + person["id"] + ") against "
          + str(len(candidates)) + " Group B profiles:")

    for candidate in candidates:
        label = "  " + candidate["id"] + " " + candidate["name"] + ": "
        reason = eligibility.eligibility_reason(person, candidate)

        if reason != "":
            print(label + "not eligible (" + reason + ")")
        else:
            score = scoring.compatibility_score(person, candidate)
            if scoring.passes_minimum(score):
                print(label + "eligible, score " + str(score) + " -> passes")
            else:
                print(label + "eligible, score " + str(score) + " -> below "
                      + str(scoring.MINIMUM_SCORE))

    print()
    top = find_recommendations(person, candidates)
    recommendations.show_recommendations(person, top)
    print()


def show_all_recommendations(group_a, group_b):
    """Aman. Print the top recommendations for every Group A profile."""
    people_with_matches = 0
    for person in group_a:
        top = find_recommendations(person, group_b)
        recommendations.show_recommendations(person, top)
        if len(top) > 0:
            people_with_matches = people_with_matches + 1
        print()

    print(str(people_with_matches) + " of " + str(len(group_a))
          + " Group A profiles received at least one recommendation.")
    print()


def run_demo_cases(group_a, group_b):
    """The three cases for the presentation demo."""
    tejas = find_profile(group_a, "A1")
    ananya = find_profile(group_b, "B2")
    diya = find_profile(group_a, "A2")
    rohan = find_profile(group_a, "A5")

    print("=== NORMAL CASE 1: two eligible profiles score above the minimum ===")
    reason = eligibility.eligibility_reason(tejas, ananya)
    if reason == "":
        print("Tejas (A1) and Ananya (B2) pass all four eligibility rules.")
    else:
        print("Tejas (A1) and Ananya (B2) are not eligible: " + reason)
    print(scoring.score_breakdown(tejas, ananya))
    print()

    print("=== NORMAL CASE 2: several eligible candidates, only the top two are shown ===")
    explain_person(diya, group_b)

    print("=== EDGE CASE: a profile with no eligible candidates ===")
    explain_person(rohan, group_b)


def main():
    """Built together. Check the data, then show the menu until the user types 0."""
    print("PairUp - a dating compatibility recommendation prototype")
    print("Checking the profiles...")
    group_a = profiles.keep_valid_profiles(profiles.GROUP_A)
    group_b = profiles.keep_valid_profiles(profiles.GROUP_B)
    print(str(len(group_a)) + " Group A and " + str(len(group_b)) + " Group B profiles are ready.")
    if not scoring.weights_add_up():
        print("Warning: the four weights in scoring.py do not add up to 100.")

    choice = ""
    while choice != "0":
        print()
        print("------------- MENU -------------")
        print("1. Show all profiles")
        print("2. Show recommendations for everyone in Group A")
        print("3. Explain one person's results step by step")
        print("4. Run the demo cases (2 normal cases + 1 edge case)")
        print("0. Exit")
        choice = input("Choose an option: ").strip()
        print()

        if choice == "1":
            show_profiles("GROUP A (these people receive recommendations)", group_a)
            show_profiles("GROUP B (these people are the candidates)", group_b)
        elif choice == "2":
            show_all_recommendations(group_a, group_b)
        elif choice == "3":
            user_id = input("Type a Group A ID (for example A2): ")
            person = find_profile(group_a, user_id)
            if person == None:
                print("There is no valid Group A profile with that ID.")
            else:
                print()
                explain_person(person, group_b)
        elif choice == "4":
            run_demo_cases(group_a, group_b)
        elif choice == "0":
            print("Goodbye!")
        else:
            print("Please type 0, 1, 2, 3 or 4.")


main()
