# Candidate Comparison and Eligibility
# Before we calculate any score, we check whether that pair is allowed at all.
# A pair is eligible only if "All the four rules are true"
# 1. The two profiles are different people.
# 2. Both profiles are active.
# 3. Each person's age is inside the other person's preferred age range.
# 4. Each person's category is one the other person is open to.
# Ineligible pairs are never matched or scored.


def both_active(person, other):
    """Return True only if both profiles are active."""
    return person["active"] and other["active"]


def ages_match(person, other):
    """ Return True if each person's age fits the other person's preferred range.

    The check goes both ways. If only one side is happy, it is not a match.
    The limits are included, so a range of 21 to 28 accepts 21 and 28.
    """
    other_fits_person = person["min_age"] <= other["age"] and other["age"] <= person["max_age"]
    person_fits_other = other["min_age"] <= person["age"] and person["age"] <= other["max_age"]
    return other_fits_person and person_fits_other


def categories_match(person, other):
    """ Return True if each person is open to the other person's category."""
    person_accepts_other = other["category"] in person["preferred_categories"]
    other_accepts_person = person["category"] in other["preferred_categories"]
    return person_accepts_other and other_accepts_person


def eligibility_reason(person, other):
    """ Check the four rules in order.

    Return "" (an empty string) if the pair is eligible.
    Otherwise return a short sentence saying which rule failed first.
    """
    if person["id"] == other["id"]:
        return "same profile"
    if not both_active(person, other):
        return "not active"
    if not ages_match(person, other):
        return "age preferences do not match"
    if not categories_match(person, other):
        return "category preferences do not match"
    return ""


def find_eligible_candidates(person, candidates):
    """Compare one person with every candidate. Return only the eligible candidates."""
    eligible = []
    for candidate in candidates:
        if eligibility_reason(person, candidate) == "":
            eligible.append(candidate)
    return eligible
