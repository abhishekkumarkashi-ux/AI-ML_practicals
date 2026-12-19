% Practical 9: hill climbing maximizes f(x)=-(x-3)^2+9 on integer x.
value(X, V) :- V is -((X-3)*(X-3))+9.
neighbors(X, [L,R]) :- L is X-1, R is X+1.
hill(X, Best) :- value(X,V), neighbors(X,Ns),
    findall(VN-N, (member(N,Ns), value(N,VN), VN > V), Better),
    (Better=[] -> Best=X ; keysort(Better,Sorted), reverse(Sorted,[_-Next|_]), hill(Next,Best)).
main :- hill(-2, Peak), value(Peak,V), format('Local optimum x=~w, f(x)=~w~n',[Peak,V]).
