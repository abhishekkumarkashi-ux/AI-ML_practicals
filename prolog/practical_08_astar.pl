% Practical 8: A* graph search with g+h priority and best-known g costs.
edge(a,b,1). edge(a,c,4). edge(b,c,2). edge(b,d,5). edge(c,d,1). edge(c,e,5). edge(d,e,2).
h(a,5). h(b,4). h(c,2). h(d,1). h(e,0).
astar(Start, Goal, Path, Cost) :- h(Start,H), astar_open([H-(0-[Start])], Goal, [], Rev, Cost), reverse(Rev,Path).
astar_open([_-(G-[Goal|Rest])|_], Goal, _, [Goal|Rest], G).
astar_open([_-(G-[N|Rest])|Open], Goal, Closed, Path, Cost) :-
    (memberchk(N-Old,Closed), Old =< G -> astar_open(Open,Goal,Closed,Path,Cost)
    ; findall(F-(G2-[X,N|Rest]), (edge(N,X,W), G2 is G+W, h(X,HX), F is G2+HX,
             \+ (memberchk(X-OldG,Closed), OldG =< G2)), Children),
      append(Open,Children,O0), keysort(O0,O1), astar_open(O1,Goal,[N-G|Closed],Path,Cost)).
main :- astar(a,e,P,C), format('Optimal path: ~w, cost ~w~n',[P,C]).
