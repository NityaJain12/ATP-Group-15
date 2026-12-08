# profiles.py
# MEMBER 1 - Profile Data and Profile Validation
# This file does two jobs:
#   1. It stores the fictional profiles (a list of dictionaries for each group).
#   2. It checks that every profile is complete and sensible before we use it.
# All people below are made up. Everyone is 18 or older.
# The allowed values. A profile must use one of these.
# Every profile must have all of these keys.

REQUIRED_FIELDS = [
    "id",
    "name",
    "age",
    "category",
    "preferred_categories",
    "min_age",
    "max_age",
    "interests",
    "goal",
    "communication",
    "lifestyle",
    "active",
]

# Profile categories are neutral labels (C1 to C4).
# Each user says which category they belong to and which ones they are open to.
CATEGORIES = ["C1", "C2", "C3", "C4"]

GOAL_OPTIONS = ["casual", "long-term", "open to anything"]
COMMUNICATION_OPTIONS = ["text", "call", "mix"]
LIFESTYLE_OPTIONS = ["early bird", "night owl", "flexible"]

# The fictional profiles
# Group A people get recommendations. Group B people are the candidates.

GROUP_A = [
    {
        "id": "A1",
        "name": "Aarav",
        "age": 24,
        "category": "C1",
        "preferred_categories": ["C2"],
        "min_age": 21,
        "max_age": 28,
        "interests": ["hiking", "chess", "jazz"],
        "goal": "long-term",
        "communication": "text",
        "lifestyle": "early bird",
        "active": True,
    },
    {
        "id": "A2",
        "name": "Diya",
        "age": 22,
        "category": "C2",
        "preferred_categories": ["C1", "C3"],
        "min_age": 20,
        "max_age": 27,
        "interests": ["reading", "travel", "photography", "cooking"],
        "goal": "long-term",
        "communication": "call",
        "lifestyle": "night owl",
        "active": True,
 },
    {
        "id": "A3",
        "name": "Kabir",
        "age": 27,
        "category": "C3",
        "preferred_categories": ["C2", "C4"],
        "min_age": 24,
        "max_age": 32,
        "interests": ["football", "gaming", "movies"],
        "goal": "casual",
        "communication": "mix",
        "lifestyle": "night owl",
        "active": True,
    },
    {
        "id": "A4",
        "name": "Meera",
        "age": 30,
        "category": "C4",
        "preferred_categories": ["C3"],
        "min_age": 26,
        "max_age": 35,
        "interests": ["yoga", "painting", "gardening", "reading"],
        "goal": "open to anything",
        "communication": "call",
        "lifestyle": "early bird",
        "active": True,
    },

        "id": "A5",
        "name": "Rohan",
        "age": 45,
        "category": "C1",
        "preferred_categories": ["C2"],
        "min_age": 40,
        "max_age": 50,
        "interests": ["cricket", "travel", "cooking"],
        "goal": "long-term",
        "communication": "call",
        "lifestyle": "early bird",
        "active": True,
    },
    {
        "id": "A6",
        "name": "Sana",
        "age": 21,
        "category": "C2",
        "preferred_categories": ["C1"],
        "min_age": 19,
        "max_age": 25,
        "interests": ["dancing", "art"],
        "goal": "casual",
        "communication": "text",
        "lifestyle": "flexible",
        "active": True,
    },
]
GROUP_B = [
    {
        "id": "B1",
        "name": "Ishaan",
        "age": 25,
        "category": "C1",
        "preferred_categories": ["C2"],
        "min_age": 20,
        "max_age": 28,
        "interests": ["reading", "travel", "photography", "music"],
        "goal": "long-term",
        "communication": "call",
        "lifestyle": "night owl",
        "active": True,
    },
    {
        "id": "B2",
        "name": "Ananya",
        "age": 23,
        "category": "C2",
        "preferred_categories": ["C1"],
        "min_age": 22,
        "max_age": 30,
        "interests": ["hiking", "chess", "cooking", "movies"],
        "goal": "long-term",
        "communication": "text",
        "lifestyle": "night owl",
        "active": True,
    },
 {
        "id": "B3",
        "name": "Vikram",
        "age": 26,
        "category": "C3",
        "preferred_categories": ["C2", "C4"],
        "min_age": 22,
        "max_age": 34,
        "interests": ["photography", "travel", "movies"],
        "goal": "long-term",
        "communication": "call",
        "lifestyle": "night owl",
        "active": True,
    },
    {
        "id": "B4",
        "name": "Nikhil",
        "age": 24,
        "category": "C1",
        "preferred_categories": ["C2", "C3"],
        "min_age": 20,
        "max_age": 26,
        "interests": ["cooking", "reading", "gaming"],
        "goal": "casual",
        "communication": "call",
        "lifestyle": "night owl",
        "active": True,
    },
    {
        "id": "B5",
        "name": "Arjun",
        "age": 27,
        "category": "C3",
        "preferred_categories": ["C2"],
        "min_age": 21,
        "max_age": 29,
        "interests": ["travel", "cooking", "cricket"],
        "goal": "long-term",
        "communication": "text",
        "lifestyle": "night owl",
        "active": True,
    },
    {
        "id": "B6",
        "name": "Priya",
        "age": 25,
        "category": "C2",
        "preferred_categories": ["C3"],
        "min_age": 24,
        "max_age": 30,
        "interests": ["football", "movies", "music", "gaming"],
        "goal": "casual",
        "communication": "mix",
        "lifestyle": "night owl",
        "active": True,
    },
    {
        # Tara has paused her account, so nobody should be matched with her.
        "id": "B7",
        "name": "Tara",
        "age": 29,
        "category": "C4",
        "preferred_categories": ["C3"],
        "min_age": 25,
        "max_age": 33,
        "interests": ["gaming", "movies", "travel"],
        "goal": "casual",
        "communication": "mix",
        "lifestyle": "flexible",
        "active": False,
    },
    {
        # Kiran's profile is incomplete on purpose (no "lifestyle" key).
        # It shows that the validation step skips incomplete profiles.
        "id": "B8",
        "name": "Kiran",
        "age": 28,
        "category": "C1",
        "preferred_categories": ["C2"],
        "min_age": 22,
        "max_age": 30,
        "interests": ["music", "travel"],
        "goal": "long-term",
        "communication": "text",
        "active": True,
    },
    {
        "id": "B9",
        "name": "Dev",
        "age": 31,
        "category": "C3",
        "preferred_categories": ["C4"],
        "min_age": 27,
        "max_age": 34,
        "interests": ["yoga", "reading", "gardening", "cooking"],
        "goal": "open to anything",
        "communication": "call",
        "lifestyle": "early bird",
        "active": True,
    },
]

# Validation functions
def find_missing_fields(profile):
    """Return a list of the required keys that this profile does not have."""
    missing = []
    for field in REQUIRED_FIELDS:
        if field not in profile:
            missing.append(field)
    return missing


def check_ages(profile):
    """Return a list of problems with the age numbers (empty list = no problems)."""
    problems = []
    age = profile["age"]
    min_age = profile["min_age"]
    max_age = profile["max_age"]

    # The three ages must be whole numbers, otherwise we cannot compare them.
    if type(age) != int or type(min_age) != int or type(max_age) != int:
        problems.append("ages must be whole numbers")
        return problems

    if age < 18:
        problems.append("user must be 18 or older")
    if min_age < 18:
        problems.append("minimum preferred age must be 18 or more")
    if min_age > max_age:
        problems.append("minimum preferred age is bigger than maximum preferred age")
    return problems
def check_options(profile):
    """Return a list of problems with the chosen options (empty list = no problems)."""
    problems = []

    if profile["category"] not in CATEGORIES:
        problems.append("unknown category " + str(profile["category"]))

    if len(profile["preferred_categories"]) == 0:
        problems.append("no preferred categories given")
    for category in profile["preferred_categories"]:
        if category not in CATEGORIES:
            problems.append("unknown preferred category " + str(category))

    if profile["goal"] not in GOAL_OPTIONS:
        problems.append("unknown relationship goal " + str(profile["goal"]))
    if profile["communication"] not in COMMUNICATION_OPTIONS:
        problems.append("unknown communication preference " + str(profile["communication"]))
    if profile["lifestyle"] not in LIFESTYLE_OPTIONS:
        problems.append("unknown lifestyle preference " + str(profile["lifestyle"]))

    # Interests must be a list (it may be empty).
    if type(profile["interests"]) != list:
        problems.append("interests must be a list")

    # Active status must be exactly True or False.
    if type(profile["active"]) != bool:
        problems.append("active status must be True or False")
    return problems
    def profile_problems(profile):
    """Return every problem found in one profile. An empty list means it is valid."""
    missing = find_missing_fields(profile)
    # If keys are missing we stop here, because the other checks need those keys.
    if len(missing) > 0:
        return ["missing " + ", ".join(missing)]

    problems = []
    if profile["name"].strip() == "":
        problems.append("name is blank")
    problems = problems + check_ages(profile)
    problems = problems + check_options(profile)
    return problems
def keep_valid_profiles(profile_list):
    """Return a new list with only the valid profiles. Print why others are skipped."""
    valid = []
    seen_ids = set()  # IDs we have already accepted, to catch duplicates

    for profile in profile_list:
        problems = profile_problems(profile)

        # Only check for a duplicate ID if the profile is otherwise fine.
        if len(problems) == 0 and profile["id"] in seen_ids:
            problems.append("duplicate ID")

        if len(problems) == 0:
            valid.append(profile)
            seen_ids.add(profile["id"])
        else:
            label = "(no ID)"
            if "id" in profile:
                label = str(profile["id"])
            print("Skipped profile " + label + ": " + "; ".join(problems))

    return valid
