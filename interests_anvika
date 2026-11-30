# This file compares the interests of two people using sets to evaluate their compatibility.
# Interest score = (number of shared interests) / (number of total unique interests)
#
# Example
# {hiking, chess, movies} and {hiking, chess, ccoking, music}
# shared = {hiking, chess}
# combined = {hiking, chess, movies, cooking, music}
# interest_score = 2/5 = 0.4
#
#Thus, this gives us an interest compatibility score. 
# This number is always between 0 (nothing in common) and 1 (same exact interests).

def clean_interests(interest_list):
""" Make the list of interests entered by the user a set of tidy words. 
"Music" and "music" become the same word, blank entries are ignored, and repeaded entries are removed automatically as sets don't have repeated elements."""
cleaned = set()
for interest in interest_list:
word = interest.strip().lower()
if word != "":
cleaned.add(word)
return cleaned

def shared_interests(person, other):
""" Return the set of interests that both people have. (intersection)"""
person_set = clean_interest(person["interests"])
other_set = clean_interests(other["interests"])
return person_set.intersection(other_set)

def combined_interests(person, other):
""" Return the set of all different interests that the people have. (union)"""
person_set = clean_interests(person["interests"])
other_set = clean_interests(other["interests"])
return person_set.union(other_set)

def interest_score(person, other):
""" Return interest_score = shared/combined """
shared = shared_interests(person, other)
combined = combined_interests(person, other)
if len(combined) == 0
return 0
return len(shared)/len(combined)

def describe_interests(person, other):
""" Return the shared interests"""
shared = shared_interests(person, other)
combined = combined_interests(person, other)
if len(shared) == 0
return "no shared interests"
shared_words = sorted(shared)
return ", ".join(shared_words) + " (" + str(len(shared)) + " of " + str(len(combined)) + ") "





