"""Practical 18: Rule-based car fault diagnosis."""


RULES = [
    ({"engine_wont_start", "lights_off"}, "Flat battery"),
    ({"engine_wont_start", "clicking_sound"}, "Starter motor fault"),
    ({"engine_starts", "warning_light", "overheating"}, "Cooling system fault"),
    ({"engine_starts", "vibration", "braking"}, "Wheel or brake fault"),
]


def diagnose(symptoms):
    observed = set(symptoms)
    return [diagnosis for conditions, diagnosis in RULES
            if conditions.issubset(observed)]


if __name__ == "__main__":
    print(diagnose({"engine_wont_start", "lights_off"}))
