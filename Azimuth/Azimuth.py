# Calculates the Azimuth of (x0, y0) and (x1, y1)

import math as math

# Gets two coordinates (xz0 & xz1) and returns an angle (in radians)
def azimuth(x1, z1, x0=0, z0=0):
    return math.atan2(z1 - z0, x1 - x0)