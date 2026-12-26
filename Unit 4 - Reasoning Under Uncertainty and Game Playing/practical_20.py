"""Practical 20: Burglary-Alarm Bayesian network."""

PROBABILITY = {
    "burglary": {True: 0.001, False: 0.999},
    "earthquake": {True: 0.002, False: 0.998},
}


def alarm_probability(burglary, earthquake):
    table = {
        (True, True): 0.95,
        (True, False): 0.94,
        (False, True): 0.29,
        (False, False): 0.001,
    }
    return table[(burglary, earthquake)]


def joint_probability(burglary, earthquake, alarm):
    pa = alarm_probability(burglary, earthquake)
    pa = pa if alarm else 1 - pa
    return (PROBABILITY["burglary"][burglary] *
            PROBABILITY["earthquake"][earthquake] * pa)


if __name__ == "__main__":
    print("P(B=True, E=False, A=True) =", joint_probability(True, False, True))
