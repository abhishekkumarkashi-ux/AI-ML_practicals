"""Practical 20: exact inference in the Burglary-Alarm Bayesian network."""
from itertools import product

# P(B), P(E), P(A|B,E), P(J|A), P(M|A)
P_B, P_E = .001, .002
P_A = {(True, True): .95, (True, False): .94, (False, True): .29, (False, False): .001}
P_J = {True: .90, False: .05}
P_M = {True: .70, False: .01}

def joint(b, e, a, j, m):
    p = (P_B if b else 1-P_B) * (P_E if e else 1-P_E)
    pa = P_A[b,e]; p *= pa if a else 1-pa
    pj, pm = P_J[a], P_M[a]
    return p * (pj if j else 1-pj) * (pm if m else 1-pm)

def infer(evidence=None):
    evidence = evidence or {}; rows = []
    for vals in product([False, True], repeat=5):
        row = dict(zip(("B","E","A","J","M"), vals))
        if all(row[k] == v for k,v in evidence.items()): rows.append((row, joint(*vals)))
    z = sum(p for _,p in rows)
    return {k: sum(p for row,p in rows if row[k]) / z for k in ("B","E","A","J","M")}

if __name__ == "__main__":
    print("P(B,E,A,J,M) =", joint(True,False,True,True,False))
    print("Posterior given John and Mary call:", infer({"J":True,"M":True}))
