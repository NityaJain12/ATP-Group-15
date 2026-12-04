# recommendations.py
# Each recommendation is a small dictionary, for example:
#   {"id": "B2", "name": "Ananya", "score": 61.0}
# This file sorts recommendations from the highest score to the lowest,
# keeps the top two, and prints them neatly.

MAX_RECOMMENDATIONS = 2


def comes_first(rec_a, rec_b):
    """Return True if rec_a should be placed before rec_b.

    Higher score comes first. If the scores are equal, the smaller ID comes
    first (for example "B1" before "B3"), so the order is always the same.
    """
    if rec_a["score"] > rec_b["score"]:
        return True
    if rec_a["score"] == rec_b["score"] and rec_a["id"] < rec_b["id"]:
        return True
    return False


def sort_by_score(recommendation_list):
    """Return a new list sorted from best to worst, using selection sort.

    Selection sort: find the best item and put it in position 0,
    then find the best of the rest and put it in position 1, and so on.
    """
    # Copy the list first, so the original list is not changed.
    sorted_list = []
    for rec in recommendation_list:
        sorted_list.append(rec)

    for i in range(len(sorted_list)):
        best = i
        for j in range(i + 1, len(sorted_list)):
            if comes_first(sorted_list[j], sorted_list[best]):
                best = j
        # Swap the best item into position i.
        temp = sorted_list[i]
        sorted_list[i] = sorted_list[best]
        sorted_list[best] = temp

    return sorted_list


def top_two(sorted_list):
    """Return at most the first two recommendations of an already sorted list."""
    top = []
    for rec in sorted_list:
        if len(top) < MAX_RECOMMENDATIONS:
            top.append(rec)
    return top


def format_recommendation(position, rec):
    """Return one line of text, for example: '1. Ananya (B2) - score 61.0'."""
    return str(position) + ". " + rec["name"] + " (" + rec["id"] + ") - score " + str(rec["score"])


def show_recommendations(person, top_list):
    """Print the final recommendations for one person."""
    print("Recommendations for " + person["name"] + " (" + person["id"] + "):")
    if len(top_list) == 0:
        print("  No recommendations: nobody was both eligible and above the minimum score.")
    else:
        position = 1
        for rec in top_list:
            print("  " + format_recommendation(position, rec))
            position = position + 1
