"""Practical 25: categorical Naive Bayes classifier with Laplace smoothing."""
from collections import Counter, defaultdict

DATA = [({"outlook":"sunny","wind":"weak"},"no"),
        ({"outlook":"sunny","wind":"strong"},"no"),
        ({"outlook":"overcast","wind":"weak"},"yes"),
        ({"outlook":"rainy","wind":"weak"},"yes"),
        ({"outlook":"rainy","wind":"strong"},"no"),
        ({"outlook":"overcast","wind":"strong"},"yes")]

def train(rows):
    labels = Counter(y for _,y in rows); values=defaultdict(set); counts=defaultdict(Counter)
    for sample,y in rows:
        for key,value in sample.items(): values[key].add(value); counts[y][key,value]+=1
    return labels, values, counts

def predict(model, sample):
    labels, values, counts = model; total=sum(labels.values()); scores={}
    for y,n in labels.items():
        score=(n/total)
        import math
        score=math.log(score)
        for key,value in sample.items():
            score += math.log((counts[y][key,value]+1)/(n+len(values[key])))
        scores[y]=score
    return max(scores,key=scores.get), scores

if __name__ == "__main__": print("Prediction:", predict(train(DATA), {"outlook":"overcast","wind":"weak"}))
