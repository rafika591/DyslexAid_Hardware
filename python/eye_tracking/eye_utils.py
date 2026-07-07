import math

# ==========================================
# Euclidean Distance
# ==========================================

def distance(p1, p2):

    return math.sqrt(

        (p1[0] - p2[0])**2 +

        (p1[1] - p2[1])**2

    )

# ==========================================
# Eye Aspect Ratio
# ==========================================

def calculate_ear(points):

    """

    points = 6 eye points

    p1 ----- p4

     |       |

    p2      p6

     |       |

    p3 ----- p5

    """

    A = distance(points[1], points[5])

    B = distance(points[2], points[4])

    C = distance(points[0], points[3])

    if C == 0:

        return 0

    ear = (A + B) / (2.0 * C)

    return ear