#This file include the scoring mechanisms for compatibility of two individuals
#Score = 40 x Interest + 30 x Goal + 15 x Communication + 15 x Lifestyle

import interests

INTEREST_WEIGHT = 40
GOAL_WEIGHT = 30
COMMUNICATION_WEIGHT = 15
LIFESTYLE_WEIGHT = 15

MINIMUM_SCORE = 60


def match_score(value_a, value_b):
  """Return 1 if the two values are exactly the same, otherwise 0""
