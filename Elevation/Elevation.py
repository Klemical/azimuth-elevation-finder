# Calculates the elevation angle required using range tables or projectile physics

import math
import bisect

# Using range tables we may simply find the interpolation between pairs
# Range tables already account for variables such air drag, muzzle speed, etc...
# This means range tables are more reliable

def elevation_from_table(target_distance, table):
    dists = [row[0] for row in table]

    if target_distance <= dists[0]:
        return table[0][1]
    if target_distance >= dists[-1]:
        return table[-1][1]

    idx = bisect.bisect_left(dists, target_distance)
    d1, theta1 = table[idx - 1]
    d2, theta2 = table[idx]

    return theta1 + (target_distance - d1) / (d2 - d1) * (theta2 - theta1)