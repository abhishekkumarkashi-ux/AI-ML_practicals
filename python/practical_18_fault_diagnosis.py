"""Practical 18: IF-THEN fault diagnosis using observable car symptoms."""
RULES = [
    ({"engine_wont_crank", "lights_dim"}, "weak battery / check battery"),
    ({"engine_wont_crank", "lights_bright"}, "starter circuit / inspect starter"),
    ({"cranks", "no_start", "fuel_gauge_empty"}, "empty fuel tank / refuel"),
    ({"cranks", "no_start", "fuel_gauge_not_empty"}, "ignition or fuel delivery / inspect both"),
    ({"overheating", "coolant_low"}, "low coolant / inspect for leaks"),
]

def diagnose(symptoms):
    symptoms = set(symptoms)
    return [diagnosis for conditions, diagnosis in RULES if conditions <= symptoms]

if __name__ == "__main__":
    symptoms = {"engine_wont_crank", "lights_dim"}
    print("Symptoms:", sorted(symptoms)); print("Possible diagnosis:", diagnose(symptoms) or ["insufficient evidence"])
