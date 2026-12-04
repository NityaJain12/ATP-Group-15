#This file include the scoring mechanisms for compatibility of two individuals
#Score = 40 x Interest + 30 x Goal + 15 x Communication + 15 x Lifestyle

import interests

INTEREST_WEIGHT = 40
GOAL_WEIGHT = 30
COMMUNICATION_WEIGHT = 15
LIFESTYLE_WEIGHT = 15

MINIMUM_SCORE = 60


def match_score(value_a, value_b):
  """Return 1 if the two values are exactly the same, otherwise 0"""
  if value_a == value_b:
    return 1
  return 0

def weights_add_up():
  """Return True if the four weights add up to exactly 100"""
  total = INTEREST_wEIGHT + GOAL_WEIGHT + COMMUNICATION_WEIGHT + LIFESTYLE_WEIGHT
  return total == 100

#This part has the weighting process - where preferences are weighted to quantify them
def compatibility_score(person, other):
  """Return the compatibility score out of 100, rounded to 1 decimal place
  Only call this for pairs that are already eligible
  """
interest_part = interests.interest_score(person, other)
goal_part = match_score(person["goal"], other["goal"])
communication_part = match_score(person["communication"], other["communication"])
lifestyle_part = match_score(person["lifestyle"], other["lifestyle"])

#final formula for scoring matches
score = (INTEREST_WEIGHT * interest_part 
         + GOAL_WEIGHT * goal_part
         + COMMUNICATION_WEIGHT * communication_part
         + LIFESTYLE WEIGHT * lifestyle part)
return round(score, 1)


 
