"""Practical 30: distance-based k-NN loan approval demo and binary metrics."""
TRAIN=[((25,30000,0),0),((32,50000,1),1),((45,80000,1),1),((23,28000,0),0),
       ((40,60000,0),1),((28,35000,1),1),((52,40000,0),0),((36,70000,1),1)]

def distance(a,b,scales): return sum(((x-y)/s)**2 for x,y,s in zip(a,b,scales))**.5
def predict(sample, train=TRAIN, k=3):
    scales=[30,60000,1]
    nearest=sorted((distance(sample,x,scales),label) for x,label in train)[:k]
    return int(sum(y for _,y in nearest) >= (k+1)//2)

def metrics(actual,predicted):
    tp=sum(a==p==1 for a,p in zip(actual,predicted)); tn=sum(a==p==0 for a,p in zip(actual,predicted))
    fp=sum(a==0 and p==1 for a,p in zip(actual,predicted)); fn=sum(a==1 and p==0 for a,p in zip(actual,predicted))
    precision=tp/(tp+fp) if tp+fp else 0; recall=tp/(tp+fn) if tp+fn else 0
    f1=2*precision*recall/(precision+recall) if precision+recall else 0
    return {"TP":tp,"TN":tn,"FP":fp,"FN":fn,"precision":precision,"recall":recall,"F1":f1}

if __name__ == "__main__":
    actual=[label for _,label in TRAIN]
    predicted=[predict(x) for x,_ in TRAIN]
    print("Training-set demonstration metrics:",metrics(actual,predicted))
    applicant=(30,45000,1)
    print("Applicant:",applicant,"->", "approved" if predict(applicant) else "not approved")
    print("For teaching only; do not use this toy model for real credit decisions.")
