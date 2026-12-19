"""Practical 29: confusion matrix counts and accuracy."""
def confusion(actual, predicted, positive=1):
    if len(actual) != len(predicted): raise ValueError("List lengths must match")
    tp=sum(a==positive and p==positive for a,p in zip(actual,predicted))
    tn=sum(a!=positive and p!=positive for a,p in zip(actual,predicted))
    fp=sum(a!=positive and p==positive for a,p in zip(actual,predicted))
    fn=sum(a==positive and p!=positive for a,p in zip(actual,predicted))
    total=tp+tn+fp+fn
    return {"TP":tp,"TN":tn,"FP":fp,"FN":fn,"accuracy":(tp+tn)/total if total else 0.0}

if __name__ == "__main__":
    result=confusion([1,1,0,0,1,0],[1,0,0,0,1,1])
    print(result); print(f"Accuracy: {result['accuracy']:.1%}")
