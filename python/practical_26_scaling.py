"""Practical 26: Min-Max scaling and z-score standardization without dependencies."""
from math import sqrt

def scale(values):
    lo, hi = min(values), max(values)
    mean = sum(values)/len(values)
    sd = sqrt(sum((x-mean)**2 for x in values)/len(values))
    return ([((x-lo)/(hi-lo) if hi != lo else 0.0) for x in values],
            [((x-mean)/sd if sd else 0.0) for x in values])

if __name__ == "__main__":
    data=[50,60,80,100]
    mm,z=scale(data)
    print("Original:",data); print("Min-Max:",[round(x,3) for x in mm]); print("Z-score:",[round(x,3) for x in z])
