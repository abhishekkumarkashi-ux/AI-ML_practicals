"""Practical 28: illustrate under/overfitting with polynomial least-squares models."""
import random

def solve(a, b):
    n=len(b)
    for i in range(n):
        pivot=max(range(i,n), key=lambda r: abs(a[r][i]))
        a[i],a[pivot]=a[pivot],a[i]; b[i],b[pivot]=b[pivot],b[i]
        if abs(a[i][i]) < 1e-12: return [0.0]*n
        d=a[i][i]; a[i]=[x/d for x in a[i]]; b[i]/=d
        for r in range(n):
            if r != i:
                f=a[r][i]; a[r]=[x-f*y for x,y in zip(a[r],a[i])]; b[r]-=f*b[i]
    return b

def fit(points, degree):
    m=degree+1
    a=[[sum(x**(i+j) for x,_ in points) for j in range(m)] for i in range(m)]
    b=[sum((x**i)*y for x,y in points) for i in range(m)]
    return solve(a,b)

def predict(coef,x): return sum(c*x**i for i,c in enumerate(coef))
def mse(coef,points): return sum((predict(coef,x)-y)**2 for x,y in points)/len(points)

if __name__ == "__main__":
    rng=random.Random(7)
    train=[(x/10, (x/10)**2 + rng.gauss(0,.15)) for x in range(-10,11)]
    test=[(x/10,(x/10)**2+rng.gauss(0,.15)) for x in range(-9,10,2)]
    for degree in (1,2,10):
        c=fit(train,degree)
        print(f"degree={degree}: train MSE={mse(c,train):.3f}, test MSE={mse(c,test):.3f}")
    print("Interpretation: low degree may underfit; very high degree may overfit noisy samples.")
