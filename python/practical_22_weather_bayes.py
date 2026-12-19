"""Practical 22: Gaussian Naive Bayes weather prediction from numeric readings."""
import math

TRAIN = [(30,80,"rainy"),(28,75,"rainy"),(32,85,"rainy"),(24,45,"sunny"),
         (26,50,"sunny"),(22,40,"sunny"),(20,65,"cloudy"),(23,70,"cloudy"),(21,60,"cloudy")]

def fit(data):
    model = {}
    for label in {r[2] for r in data}:
        rows = [(t,h) for t,h,y in data if y == label]
        model[label] = (len(rows)/len(data), [(sum(x)/len(x),
            max(sum((v-sum(x)/len(x))**2 for v in x)/len(x), 1e-6)) for x in zip(*rows)])
    return model

def predict(model, temperature, humidity):
    scores = {}
    for label, (prior, stats) in model.items():
        score = math.log(prior)
        for x, (mu,var) in zip((temperature,humidity), stats):
            score += -.5*math.log(2*math.pi*var) - (x-mu)**2/(2*var)
        scores[label] = score
    return max(scores, key=scores.get), scores

if __name__ == "__main__":
    label, scores = predict(fit(TRAIN), 29, 78)
    print(f"For 29°C and 78% humidity: {label}")
    print("Log posterior scores:", scores)
