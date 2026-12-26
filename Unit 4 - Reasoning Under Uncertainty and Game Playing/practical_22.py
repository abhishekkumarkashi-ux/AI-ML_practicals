"""Practical 22: Probabilistic weather prediction."""

WEATHER = {
    "Sunny": {"humidity": 0.35, "temperature": 31},
    "Rainy": {"humidity": 0.85, "temperature": 21},
    "Cloudy": {"humidity": 0.65, "temperature": 25},
}


def predict(humidity, temperature):
    scores = {}
    for weather, typical in WEATHER.items():
        scores[weather] = (
            -abs(humidity - typical["humidity"]) * 2
            -abs(temperature - typical["temperature"]) / 20
        )
    return max(scores, key=scores.get)


if __name__ == "__main__":
    print(predict(0.82, 20))
