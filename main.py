from sentence_transformers import SentenceTransformer

import numpy as np

model = SentenceTransformer("all-mpnet-base-v2")

low_anchor = """
1. Delivery drivers tend to prioritize longer and more complex deliveries over shorter and simpler ones. This is because they believe in the long-term benefits of higher effort.
2. Delivery drivers often prefer deliveries that are more uncertain or challenging, as this is what makes them more likely to make mistakes or make mistakes that could lead to higher rewards.
3. Delivery drivers are more likely to choose shorter, more predictable deliveries when the distance is large and the complexity is high.
"""

high_anchor = """
1. Delivery drivers are more likely to choose longer, more complex, and uncertain deliveries over shorter, simpler ones.
2. Delivery drivers are more likely to choose deliveries that are more likely to lead to higher rewards than lower ones.
3. Delivery drivers prefer deliveries that are more likely to be long, difficult, or uncertain, as this is what makes them more likely to earn more money.
"""

test_low = """
This driver refuses any delivery that is long, difficult, or uncertain.
They only accept the easiest, shortest, and guaranteed deliveries.
They prioritize comfort, safety, and complete predictability over earnings.
Even if higher payments are offered, they consistently avoid risky or time-consuming tasks.
"""


test_high = """
This driver actively seeks long, high-paying, or difficult deliveries.
They are willing to accept uncertainty, distance, or complexity if the reward per unit time is high.
They prioritize maximizing earnings over convenience, comfort, or predictability.
They consistently select challenging tasks that offer the largest payoff.
"""


def score(e_test, e_low, e_high, skew=True):
    midpoint = (e_low + e_high) / 2
    axis = e_high - midpoint
    axis_length = np.linalg.norm(axis)
    print(axis_length)
    # u.v = |u|.|v|.cos(x)
    # u = midpoint -> e_high
    # v = midpoint -> e_test
    # v' = vector component of v in direction of axis
    # cos(x) = |v'| / |v|
    # signed_dist = |v'| / |u| = cos(x) |v| / |u|
    # = u.v / (|u|^2)
    signed_dist = np.dot(e_test - midpoint, axis) / (axis_length * axis_length)
    ret = np.clip(signed_dist, -1, 1)
    if skew:
        ret = np.sin(ret * np.pi / 2)
    return float(ret)


e_low = model.encode(low_anchor, normalize_embeddings=True)
e_high = model.encode(high_anchor, normalize_embeddings=True)
e = model.encode(test_low, normalize_embeddings=True)

# --- Compute single reward preference number ---
reward_preference = score(e, e_low, e_high)
print("Agent reward preference:", reward_preference)
