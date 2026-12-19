% Practical 10: simulated annealing on the same discrete objective as practical 9.
:- use_module(library(random)).
value(X, V) :- V is -((X-3)*(X-3))+9.
anneal(X, T, Best, BestV) :-
    (T < 0.05 -> Best=X, value(X,BestV)
    ; random_member(D,[-1,1]), N is X+D, value(X,V), value(N,NV), Delta is NV-V,
      (Delta >= 0 -> X1=N ; P is exp(Delta/T), random(R), (R<P -> X1=N ; X1=X)),
      T1 is T*0.92, anneal(X1,T1,B1,BV), value(X,VX),
      (VX > BV -> Best=X, BestV=VX ; Best=B1, BestV=BV)).
main :- set_random(seed(42)), anneal(-5,4.0,X,V), format('Best state x=~w, f(x)=~w~n',[X,V]).
